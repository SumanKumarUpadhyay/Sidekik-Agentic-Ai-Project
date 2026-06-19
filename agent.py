
import uuid
import os
import re
from datetime import datetime
from typing import Annotated, Any, Dict, List, Optional

from dotenv import load_dotenv
from langchain_core.messages import AIMessage, HumanMessage, SystemMessage
from langchain_groq import ChatGroq
from langgraph.checkpoint.memory import MemorySaver
from langgraph.graph import END, START, StateGraph
from langgraph.graph.message import add_messages
from langgraph.prebuilt import ToolNode
from pydantic import BaseModel, Field
from typing_extensions import TypedDict

import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from tools import get_tools, SANDBOX_DIR

load_dotenv(override=True)


# ── 1. State ──────────────────────────────────────────────────────────────────

class State(TypedDict):
    messages:             Annotated[List[Any], add_messages]
    success_criteria:     str
    feedback_on_work:     Optional[str]
    success_criteria_met: bool
    user_input_needed:    bool
    attempt:              int


# ── 2. Evaluator output schema ────────────────────────────────────────────────

class EvalResult(BaseModel):
    feedback:             str  = Field(description="One sentence feedback")
    success_criteria_met: bool = Field(description="True if answer is complete")
    user_input_needed:    bool = Field(description="True only if assistant asked user a question")


# ── 3. Agent ──────────────────────────────────────────────────────────────────

class SidekickAgent:

    def __init__(self):
        self.tools     = get_tools()
        self.thread_id = str(uuid.uuid4())
        self.memory    = MemorySaver()

        # Worker: strong model with tools
        self.worker_llm = ChatGroq(
            model="llama3-groq-70b-8192-tool-use-preview",
            temperature=0.1,
        ).bind_tools(self.tools)

        # Fallback: used when tool call fails
        self.fallback_llm = ChatGroq(
            model="llama-3.3-70b-versatile",
            temperature=0.1,
        )

        # Evaluator: small fast model, structured output
        self.evaluator_llm = ChatGroq(
            model="llama-3.1-8b-instant",
            temperature=0.0,
        ).with_structured_output(EvalResult)

        self.graph = self._build_graph()


    # ── System prompt ─────────────────────────────────────────────────────────

    def _system_prompt(self, state: State) -> str:
        criteria = (state.get("success_criteria") or "").strip()
        default  = "Answer is thorough, accurate, and well-formatted in markdown with sources."
        has_custom = bool(criteria) and criteria != default

        criteria_block = f"""
━━━ SUCCESS CRITERIA — FOLLOW THIS EXACTLY ━━━
{criteria}
Shape your entire answer around this before finishing.
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
""" if has_custom else ""

        feedback_block = (
            f"\n⚠️ PREVIOUS ATTEMPT REJECTED — Fix this: {state['feedback_on_work']}\n"
            if state.get("feedback_on_work") else ""
        )

        return f"""You are Sidekick — a professional AI research assistant with web search.

TODAY: {datetime.now().strftime("%A, %d %B %Y · %H:%M")}
{criteria_block}{feedback_block}
━━━ WORKFLOW ━━━
1. Use web_search to get current, accurate information
2. Use wikipedia_search for encyclopedic depth if needed
3. Write ONE complete answer that satisfies the success criteria

━━━ OUTPUT FORMAT ━━━
## [Topic Title]
Brief overview with **bold key terms**.

### Key Points
- Detailed point
- Detailed point

### [More sections as needed]

**Sources:**
- [Title](URL)

━━━ RULES ━━━
- NEVER say "I don't have access" — use search tools
- ONE tool call at a time, wait for result
- Simple greetings → answer directly, no tools needed
- ALWAYS meet the success criteria before finishing"""


    # ── Worker node ───────────────────────────────────────────────────────────

    def _worker(self, state: State) -> Dict[str, Any]:
        messages = list(state["messages"])
        sys_prompt = self._system_prompt(state)

        # Refresh or insert system message
        for m in messages:
            if isinstance(m, SystemMessage):
                m.content = sys_prompt
                break
        else:
            messages = [SystemMessage(content=sys_prompt)] + messages

        try:
            response = self.worker_llm.invoke(messages)
        except Exception as e:
            # Tool call broken → fallback to plain LLM
            if "tool_use_failed" in str(e) or "400" in str(e):
                user_q   = next((m.content for m in reversed(messages) if isinstance(m, HumanMessage)), "")
                criteria = (state.get("success_criteria") or "").strip()
                response = self.fallback_llm.invoke([
                    SystemMessage(content=sys_prompt),
                    HumanMessage(content=(
                        f"Question: {user_q}\n\n"
                        f"{'Success criteria: ' + criteria if criteria else ''}\n\n"
                        "Answer thoroughly using your knowledge. "
                        "Use clean markdown with headings, bullets, bold terms, and sources."
                    ))
                ])
            else:
                raise

        return {
            "messages": [response],
            "attempt":  state.get("attempt", 0) + 1,
        }


    def _worker_router(self, state: State) -> str:
        """Send to tools if worker made a tool call, otherwise evaluate."""
        last = state["messages"][-1]
        if hasattr(last, "tool_calls") and last.tool_calls:
            return "tools"
        return "evaluator"


    # ── Evaluator node ────────────────────────────────────────────────────────

    def _evaluator(self, state: State) -> Dict[str, Any]:
        last_reply = state["messages"][-1].content or ""
        user_q     = next((m.content for m in reversed(state["messages"]) if isinstance(m, HumanMessage)), "")
        criteria   = (state.get("success_criteria") or "").strip()
        attempt    = state.get("attempt", 1)

        # After 2 attempts always accept — prevents infinite loop
        if attempt >= 2:
            return {
                "messages":             [{"role": "assistant", "content": "📋 Answer accepted after revision."}],
                "feedback_on_work":     "Accepted.",
                "success_criteria_met": True,
                "user_input_needed":    False,
            }

        criteria_check = (
            f"The user set this success criteria: {criteria}\nCheck if the answer satisfies it.\n"
            if criteria else "Check if the answer is complete and well-structured.\n"
        )

        result = self.evaluator_llm.invoke([
            SystemMessage(content="You evaluate if an AI assistant answered a question properly."),
            HumanMessage(content=(
                f"Question: {user_q}\n"
                f"{criteria_check}"
                f"Answer: {last_reply[:2000]}\n\n"
                "Rules:\n"
                "- success_criteria_met=true if answer is complete and addresses the question\n"
                "- success_criteria_met=false ONLY if answer is empty or totally off-topic\n"
                "- user_input_needed=true ONLY if answer literally starts with 'Question:'\n"
                "- Be lenient — if a real answer was given, mark it done"
            )),
        ])

        return {
            "messages":             [{"role": "assistant", "content": f"📋 {result.feedback}"}],
            "feedback_on_work":     result.feedback,
            "success_criteria_met": result.success_criteria_met,
            "user_input_needed":    result.user_input_needed,
        }


    def _eval_router(self, state: State) -> str:
        """Done if criteria met or user input needed, otherwise retry worker."""
        if state["success_criteria_met"] or state["user_input_needed"]:
            return "END"
        return "worker"


    # ── Build graph ───────────────────────────────────────────────────────────

    def _build_graph(self):
        g = StateGraph(State)

        g.add_node("worker",    self._worker)
        g.add_node("tools",     ToolNode(tools=self.tools))
        g.add_node("evaluator", self._evaluator)

        g.add_edge(START, "worker")
        g.add_conditional_edges("worker",    self._worker_router, {"tools": "tools", "evaluator": "evaluator"})
        g.add_edge("tools", "worker")
        g.add_conditional_edges("evaluator", self._eval_router,   {"worker": "worker", "END": END})

        return g.compile(checkpointer=self.memory)


    # ── Auto-save logic ───────────────────────────────────────────────────────

    SAVE_KEYWORDS = [
        "report", "document", "write up", "writeup", "essay", "article",
        "summary", "summarise", "summarize", "page", "file", "draft",
        "prepare", "create a", "generate a", "make a", "research paper",
        "write a", "save", "store", "detailed",
    ]

    def _should_save(self, message: str, success_criteria: str) -> bool:
        """True only when user asked for a document, report, or file."""
        combined = (message + " " + success_criteria).lower()
        return any(kw in combined for kw in self.SAVE_KEYWORDS)

    def _save_to_sandbox(self, message: str, answer: str) -> str:
        """Save answer as a markdown file. Returns filename."""
        os.makedirs(SANDBOX_DIR, exist_ok=True)
        title     = re.sub(r"[^a-zA-Z0-9 ]", "", message[:50]).strip()
        title     = "_".join(title.split()) or "output"
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename  = f"{title}_{timestamp}.md"

        with open(os.path.join(SANDBOX_DIR, filename), "w", encoding="utf-8") as f:
            f.write(f"# {message}\n\n")
            f.write(f"*Generated by Sidekick — {datetime.now().strftime('%d %B %Y, %H:%M')}*\n\n---\n\n")
            f.write(answer)

        return filename


    # ── Public run method ─────────────────────────────────────────────────────

    def run(self, message: str, success_criteria: str, history: list) -> list:
        config = {"configurable": {"thread_id": self.thread_id}}

        result = self.graph.invoke(
            {
                "messages":             message,
                "success_criteria":     success_criteria.strip() if success_criteria else "",
                "feedback_on_work":     None,
                "success_criteria_met": False,
                "user_input_needed":    False,
                "attempt":              0,
            },
            config=config,
        )

        # Extract main reply and evaluator feedback
        real_reply = ""
        eval_reply = ""
        for m in reversed(result["messages"]):
            content = (
                m.get("content", "") if isinstance(m, dict)
                else getattr(m, "content", "")
            )
            if not real_reply and not content.startswith("📋") and content.strip():
                real_reply = content
            if not eval_reply and content.startswith("📋"):
                eval_reply = content
            if real_reply and eval_reply:
                break

        real_reply = real_reply or "Sorry, I could not generate an answer. Please try again."
        eval_reply = eval_reply or "📋 Done."

        # Auto-save if user asked for a document/report
        saved_note = ""
        if self._should_save(message, success_criteria or ""):
            try:
                filename   = self._save_to_sandbox(message, real_reply)
                saved_note = f"\n\n---\n📁 **Saved to** `sandbox/{filename}`"
                eval_reply += f"  ·  💾 Saved → `sandbox/{filename}`"
            except Exception as e:
                saved_note = f"\n\n⚠️ Could not save file: {e}"

        return history + [
            {"role": "user",      "content": message},
            {"role": "assistant", "content": real_reply + saved_note},
            {"role": "assistant", "content": eval_reply},
        ]


    def reset(self):
        """Start a fresh conversation."""
        self.thread_id = str(uuid.uuid4())
        self.memory    = MemorySaver()
        self.graph     = self._build_graph()