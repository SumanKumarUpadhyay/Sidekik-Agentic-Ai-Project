
import os
from langchain_core.tools import tool
from langchain_community.agent_toolkits import FileManagementToolkit
from langchain_community.tools.wikipedia.tool import WikipediaQueryRun
from langchain_community.utilities.wikipedia import WikipediaAPIWrapper

# Sandbox folder for file operations
SANDBOX_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "sandbox")
os.makedirs(SANDBOX_DIR, exist_ok=True)


@tool
def web_search(query: str) -> str:
    """Search the web for current info, news, facts, or any topic."""
    try:
        from duckduckgo_search import DDGS
        with DDGS() as ddgs:
            results = list(ddgs.text(query, max_results=5))
        if not results:
            return "No results found. Try rephrasing your query."
        return "\n\n".join(
            f"Title: {r.get('title', '')}\nURL: {r.get('href', '')}\nSummary: {r.get('body', '')}"
            for r in results
        )
    except Exception as e:
        return f"Search failed: {e}"


@tool
def wikipedia_search(query: str) -> str:
    """Look up detailed factual info on Wikipedia.
    Best for: people, history, science, places, concepts."""
    try:
        wiki = WikipediaQueryRun(api_wrapper=WikipediaAPIWrapper(top_k_results=2))
        return wiki.run(query)
    except Exception as e:
        return f"Wikipedia lookup failed: {e}"


def get_tools():
    """Return all available tools."""
    file_tools = FileManagementToolkit(root_dir=SANDBOX_DIR).get_tools()
    return [web_search, wikipedia_search] + file_tools