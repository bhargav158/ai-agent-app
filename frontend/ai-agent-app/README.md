# ⬡ AgentOS — AI Task Automation Agent

> An autonomous AI agent that breaks down high-level goals into tasks, executes them using tools, and streams its reasoning live — built with FastAPI, React, and Claude.

![Python](https://img.shields.io/badge/Python-3.11+-blue?style=flat-square&logo=python)
![FastAPI](https://img.shields.io/badge/FastAPI-0.115-009688?style=flat-square&logo=fastapi)
![React](https://img.shields.io/badge/React-18-61DAFB?style=flat-square&logo=react)
![Claude](https://img.shields.io/badge/Claude-Sonnet_4-orange?style=flat-square)
![License](https://img.shields.io/badge/License-MIT-green?style=flat-square)

---

## 🎯 What It Does

AgentOS lets you type a high-level productivity goal and watch an AI agent:

1. **Plan** — Break the goal into sub-tasks
2. **Act** — Call tools (web search, note saving, summarization, etc.)
3. **Observe** — Process tool results and adapt
4. **Repeat** — Continue until the goal is complete
5. **Summarize** — Deliver a clean final output

All reasoning and tool usage streams live to the React dashboard via WebSockets.

---

## 🖥️ Screenshots

```
┌─────────────────────────────────────────────────────────────┐
│  ⬡ AGENTOS    Autonomous Task Execution          ● RUNNING  │
├──────────────────────┬──────────────────────────────────────┤
│  MISSION OBJECTIVE   │  LIVE EXECUTION FEED          ● LIVE │
│  ┌────────────────┐  │  ┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄  │
│  │ Research top 5 │  │  🚀 AGENT STARTED                    │
│  │ AI frameworks  │  │  💭 THOUGHT · Iteration 1            │
│  └────────────────┘  │     I'll start by searching...       │
│  ▶ DEPLOY AGENT      │  🔍 TOOL CALL · web_search #1        │
│                      │  ✅ RESULT · web_search #1           │
│  AGENT METRICS       │  📝 TOOL CALL · save_note #2         │
│  12  5  5  ✓         │  🎯 MISSION COMPLETE                  │
└──────────────────────┴──────────────────────────────────────┘
```

---

## 🏗️ Architecture

```
┌─────────────────┐     WebSocket      ┌──────────────────┐
│   React Frontend│◄──────────────────►│  FastAPI Backend │
│                 │    (streaming)      │                  │
│  - GoalInput    │                    │  - /ws/agent     │
│  - EventFeed    │                    │  - TaskAgent     │
│  - Dashboard    │                    │  - Tools         │
└─────────────────┘                    └────────┬─────────┘
                                                │
                                                ▼
                                    ┌───────────────────────┐
                                    │   Anthropic Claude API │
                                    │   (Tool Use / Agents)  │
                                    └───────────────────────┘
```

### Agent Loop (ReAct Pattern)
```
Goal → Plan → [Think → Tool Call → Observe] × N → Final Summary
```

---

## 🛠️ Tech Stack

| Layer     | Technology              |
|-----------|------------------------|
| Frontend  | React 18 + Vite        |
| Styling   | Pure CSS (custom design system) |
| Backend   | FastAPI + Python 3.11  |
| AI        | Claude claude-sonnet-4 (Tool Use) |
| Protocol  | WebSockets (real-time streaming) |

---

## 🚀 Getting Started

### Prerequisites
- Python 3.11+
- Node.js 18+
- Anthropic API key ([get one here](https://console.anthropic.com))

### Backend Setup

```bash
cd backend

# Install dependencies
pip install -r requirements.txt

# Set your API key
cp .env.example .env
# Edit .env and add: ANTHROPIC_API_KEY=your_key_here

# Start the server
uvicorn main:app --reload --port 8000
```

### Frontend Setup

```bash
cd frontend

# Install dependencies
npm install

# Start dev server
npm run dev
```

Open [http://localhost:3000](http://localhost:3000) 🎉

---

## 🔧 Available Tools

The agent has access to these tools:

| Tool | Description |
|------|-------------|
| `web_search` | Search the web for current information |
| `save_note` | Save findings to in-memory storage |
| `read_notes` | Retrieve previously saved notes |
| `summarize_text` | Condense long text into bullet points |
| `create_task_list` | Build a structured, prioritized task plan |
| `get_current_time` | Get the current date and time |

### Adding Custom Tools

1. Add your tool definition to `TOOLS` in `backend/tools.py`
2. Implement the execution function
3. Add it to the `execute_tool` dispatcher

```python
# In tools.py
TOOLS.append({
    "name": "send_email",
    "description": "Send an email to a recipient",
    "input_schema": {
        "type": "object",
        "properties": {
            "to": {"type": "string"},
            "subject": {"type": "string"},
            "body": {"type": "string"}
        },
        "required": ["to", "subject", "body"]
    }
})
```

---

## 🌱 Extending the Project

Ideas to level up this project:

- **Real web search**: Integrate [Tavily API](https://tavily.com) for actual web results
- **Persistent storage**: Replace in-memory notes with SQLite or PostgreSQL
- **File system tools**: Let the agent read/write actual files
- **Email/Calendar**: Connect to Gmail or Google Calendar APIs
- **Agent memory**: Add vector DB (Chroma/Pinecone) for long-term memory
- **Multi-agent**: Spawn sub-agents for parallel task execution
- **Authentication**: Add user accounts to save agent histories

---

## 📁 Project Structure

```
ai-agent-app/
├── backend/
│   ├── main.py          # FastAPI app + WebSocket endpoint
│   ├── agent.py         # Agentic loop (ReAct pattern)
│   ├── tools.py         # Tool definitions + execution
│   ├── requirements.txt
│   └── .env.example
├── frontend/
│   ├── src/
│   │   ├── App.jsx             # Root component + WebSocket logic
│   │   ├── App.css             # Full design system
│   │   └── components/
│   │       ├── GoalInput.jsx   # Goal entry + examples
│   │       ├── AgentDashboard.jsx # Metrics panel
│   │       └── EventFeed.jsx   # Live event stream
│   ├── index.html
│   ├── package.json
│   └── vite.config.js
└── README.md
```

---

## 📚 Key Concepts Demonstrated

- **Agentic AI Loop**: The ReAct (Reasoning + Acting) pattern used by modern AI agents
- **Tool Use / Function Calling**: How LLMs interact with external systems
- **Real-time Streaming**: WebSocket-based event streaming from backend to UI
- **FastAPI**: Modern async Python web framework
- **React State Management**: Handling complex async UI state

---

## 🤝 Contributing

Pull requests welcome! For major changes, open an issue first.

---

## 📄 License

MIT — use freely, attribution appreciated.

---

*Built to demonstrate full-stack AI agent development. Great for learning agentic patterns, FastAPI, and React.*
