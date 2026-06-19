# 🚀 Sidekick - Agentic AI Research Assistant

<p align="center">
  <strong>An Intelligent, Tool-Using AI Assistant powered by LangGraph, Groq LLM, and Real-Time Knowledge Retrieval.</strong>
</p>

<p align="center">
  Sidekick is designed to act like a personal AI co-worker that can search the web, fetch news, access Wikipedia, find nearby places, perform calculations, generate reports, and evaluate its own responses before presenting them to the user.
</p>

---

## 🌟 Overview

Traditional chatbots generate answers based only on their training data. Sidekick goes beyond that by combining Large Language Models with external tools and real-time information sources.

The system uses an Agentic AI architecture where the AI can decide which tools to use, gather information, evaluate its own output, and improve the final response before delivering it to the user.

Whether you're conducting research, looking for nearby restaurants, reading the latest news, generating reports, or asking factual questions, Sidekick provides accurate and up-to-date answers using a fully autonomous workflow.

---

## ✨ Key Features

### 🔍 Real-Time Web Search

Searches the internet using DuckDuckGo and retrieves relevant information without requiring paid APIs.

### 📖 Wikipedia Knowledge Retrieval

Fetches factual and structured information directly from Wikipedia.

### 📰 Live News Aggregation

Collects trending and topic-specific news from RSS feeds and search results.

### 📍 Smart Location Awareness

Automatically finds nearby restaurants and places using OpenStreetMap.

### 📁 File Operations

Reads, writes, and saves reports directly into the local sandbox directory.

### 🧠 Self-Evaluating Agent

The AI evaluates its own answers and verifies whether the response satisfies user requirements.

### 💾 Automated Report Generation

Creates structured markdown reports and stores them automatically.

### 🌐 Multi-Language Support

Supports English, Hindi, and other languages.

### ⚡ High-Speed Inference

Powered by Groq's ultra-fast Llama models for low-latency responses.

---

# 🎯 Problem Statement

Most AI assistants suffer from one or more of the following limitations:

* Outdated knowledge
* Lack of access to real-time information
* No ability to interact with external tools
* No response quality validation
* Limited task automation

Sidekick addresses these challenges by combining:

* Large Language Models
* Tool Calling
* Agentic Reasoning
* Real-Time Retrieval
* Self-Evaluation

into a single intelligent system.

---

# 🏗️ System Architecture

```text
                         USER
                           │
                           ▼
                 Sidekick AI Assistant
                           │
                           ▼
                  Intent Detection Layer
                           │
      ┌────────────────────┼────────────────────┐
      │                    │                    │
      ▼                    ▼                    ▼
 Web Search         Wikipedia Tool      Location Tool
      │                    │                    │
      └────────────────────┼────────────────────┘
                           │
                           ▼
                    Groq LLM Worker
                           │
                           ▼
                     Answer Draft
                           │
                           ▼
                    AI Evaluator Agent
                           │
          ┌────────────────┴───────────────┐
          │                                │
          ▼                                ▼
      Improve                         Approved
          │                                │
          └────────────────┬───────────────┘
                           ▼
                     Final Response
                           │
                           ▼
                       Streamlit UI
```

---

# 🔄 Agent Workflow

```text
User Query
    │
    ▼
Intent Detection
    │
    ▼
Tool Selection
    │
    ▼
Information Gathering
    │
    ▼
Response Generation
    │
    ▼
Answer Evaluation
    │
    ▼
Quality Check
    │
    ▼
Final Response
```

---

# 🛠️ Technology Stack

| Category         | Technology     |
| ---------------- | -------------- |
| Language         | Python         |
| Agent Framework  | LangGraph      |
| LLM Provider     | Groq           |
| LLM Model        | Llama 3        |
| Frontend         | Streamlit      |
| Search Engine    | DuckDuckGo     |
| Knowledge Source | Wikipedia      |
| Location Service | OpenStreetMap  |
| Memory           | SQLite         |
| Report Storage   | Markdown Files |

---

# 📂 Project Structure

```text
Sidekik-Agentic-Ai-Project/
│
├── app.py
├── agent.py
├── tools.py
│
├── sandbox/
│   └── Generated Reports
│
├── requirements.txt
├── .env
└── README.md
```

---

# 🚀 Installation

### 1. Clone Repository

```bash
git clone https://github.com/SumanKumarUpadhyay/Sidekik-Agentic-Ai-Project.git

cd Sidekik-Agentic-Ai-Project
```

### 2. Create Virtual Environment

```bash
python -m venv venv
```

### 3. Activate Environment

#### Windows

```bash
venv\Scripts\activate
```

#### Linux / Mac

```bash
source venv/bin/activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure Environment Variables

Create a `.env` file:

```env
GROQ_API_KEY=your_groq_api_key
```

### 6. Run Application

```bash
streamlit run app.py
```

---

# 🎮 Example Queries

### Research

```text
Search latest AI developments
```

```text
Explain Retrieval-Augmented Generation
```

### News

```text
Show trending technology news today
```

```text
Latest business news
```

### Location

```text
Best restaurants near me under 3km
```

```text
Nearby cafes with good ratings
```

### Reports

```text
Write a report on Artificial Intelligence
```

```text
Generate a summary of climate change impacts
```

### Utilities

```text
What time is it now?
```

```text
Calculate (25*4+10)/2
```

---

# 📊 Core Capabilities

| Capability             | Supported |
| ---------------------- | --------- |
| Web Search             | ✅         |
| Wikipedia Retrieval    | ✅         |
| News Fetching          | ✅         |
| Location Search        | ✅         |
| File Operations        | ✅         |
| Report Generation      | ✅         |
| Self Evaluation        | ✅         |
| Multi-Language Support | ✅         |
| Agentic Workflow       | ✅         |

---

# 🧠 Agentic AI Design

Unlike traditional chatbots, Sidekick follows an Agentic workflow:

### Worker Agent

Responsible for:

* Understanding the query
* Selecting tools
* Gathering information
* Drafting responses

### Evaluator Agent

Responsible for:

* Reviewing the answer
* Checking quality
* Validating success criteria
* Suggesting improvements

This two-stage architecture improves response quality and reliability.

---

# 📈 Performance

| Operation         | Average Response Time |
| ----------------- | --------------------- |
| Basic Query       | 2-3 Seconds           |
| Web Search        | 4-5 Seconds           |
| News Search       | 4-6 Seconds           |
| Restaurant Search | 5-6 Seconds           |
| Report Generation | 6-8 Seconds           |

---

# 🔮 Future Enhancements

* 🎤 Voice Input Support
* 📄 PDF Export
* 🤖 Multi-Agent Collaboration
* 🧠 Long-Term Memory
* 🌦️ Weather Integration
* 📱 WhatsApp Assistant
* 🖼️ OCR & Image Understanding
* 📊 Analytics Dashboard
* ☁️ Cloud Deployment

---

# 🎓 Learning Outcomes

Through this project, I gained practical experience in:

* Agentic AI Systems
* LangGraph Workflows
* Prompt Engineering
* Tool Calling
* LLM Integration
* Real-Time Information Retrieval
* Streamlit Development
* API Integration
* Autonomous AI Agents
* Production-Oriented AI Applications

---

# 👨‍💻 Author

## Suman Kumar Upadhyay

AI/ML Engineer | Generative AI Enthusiast

Focused on:

* Artificial Intelligence
* Machine Learning
* Deep Learning
* Large Language Models
* Agentic AI Systems
* Retrieval-Augmented Generation (RAG)

### Connect With Me

🔗 LinkedIn
https://www.linkedin.com/in/suman-kumar-9754752ab/

🔗 GitHub
https://github.com/SumanKumarUpadhyay

---

## ⭐ Support the Project

If you found this project useful:

* ⭐ Star this repository
* 🍴 Fork the project
* 🐛 Report issues
* 🚀 Suggest new features
* 🤝 Contribute improvements

---

<p align="center">
  Built with ❤️ by Suman Kumar Upadhyay
</p>
