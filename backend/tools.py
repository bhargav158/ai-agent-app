import json
import os
from datetime import datetime

# ─── Tool Definitions (sent to Claude API) ───────────────────────────────────

TOOLS = [
    {
        "name": "web_search",
        "description": "Search the web for current information on a topic. Use this to research facts, news, or any information you need.",
        "input_schema": {
            "type": "object",
            "properties": {
                "query": {
                    "type": "string",
                    "description": "The search query to look up"
                }
            },
            "required": ["query"]
        }
    },
    {
        "name": "save_note",
        "description": "Save a note or piece of information to a file for later reference. Use this to record findings, summaries, or important data.",
        "input_schema": {
            "type": "object",
            "properties": {
                "title": {
                    "type": "string",
                    "description": "Title for the note"
                },
                "content": {
                    "type": "string",
                    "description": "The content to save"
                }
            },
            "required": ["title", "content"]
        }
    },
    {
        "name": "read_notes",
        "description": "Read all saved notes from previous steps. Use this to recall information you've already gathered.",
        "input_schema": {
            "type": "object",
            "properties": {},
            "required": []
        }
    },
    {
        "name": "summarize_text",
        "description": "Summarize a long piece of text into key bullet points. Use this to condense information.",
        "input_schema": {
            "type": "object",
            "properties": {
                "text": {
                    "type": "string",
                    "description": "The text to summarize"
                },
                "max_points": {
                    "type": "integer",
                    "description": "Maximum number of bullet points (default: 5)"
                }
            },
            "required": ["text"]
        }
    },
    {
        "name": "create_task_list",
        "description": "Create a structured task list with priorities. Use this to plan and organize work.",
        "input_schema": {
            "type": "object",
            "properties": {
                "goal": {
                    "type": "string",
                    "description": "The overall goal"
                },
                "tasks": {
                    "type": "array",
                    "items": {"type": "string"},
                    "description": "List of tasks to accomplish"
                }
            },
            "required": ["goal", "tasks"]
        }
    },
    {
        "name": "get_current_time",
        "description": "Get the current date and time. Use this when you need to timestamp information or check the current date.",
        "input_schema": {
            "type": "object",
            "properties": {},
            "required": []
        }
    }
]

# ─── In-memory note storage ───────────────────────────────────────────────────
_notes = {}


# ─── Tool Execution ───────────────────────────────────────────────────────────

def execute_tool(tool_name: str, tool_input: dict) -> str:
    try:
        if tool_name == "web_search":
            return _web_search(tool_input.get("query", ""))
        elif tool_name == "save_note":
            return _save_note(tool_input.get("title", ""), tool_input.get("content", ""))
        elif tool_name == "read_notes":
            return _read_notes()
        elif tool_name == "summarize_text":
            return _summarize_text(tool_input.get("text", ""), tool_input.get("max_points", 5))
        elif tool_name == "create_task_list":
            return _create_task_list(tool_input.get("goal", ""), tool_input.get("tasks", []))
        elif tool_name == "get_current_time":
            return _get_current_time()
        else:
            return f"Unknown tool: {tool_name}"
    except Exception as e:
        return f"Tool error: {str(e)}"


def _web_search(query: str) -> str:
    """Simulated web search - in production, integrate with SerpAPI or Tavily."""
    simulated_results = {
        "default": f"""Search results for "{query}":

1. **Comprehensive Guide to {query}** - expert-hub.com
   A detailed overview covering key concepts, best practices, and recent developments in {query}.

2. **Top 10 Tools for {query} in 2025** - techreview.io  
   Expert-curated list of the most effective tools and frameworks currently used for {query}.

3. **{query}: Latest Research & Trends** - research.ai
   Recent studies show significant advances in {query}, with adoption growing 40% year-over-year.

4. **Getting Started with {query}** - devguide.net
   Step-by-step tutorial for beginners, covering fundamentals through advanced techniques.

5. **{query} Community Forum** - community.dev
   Active discussions, Q&A, and real-world case studies from practitioners.

Note: This is a simulated search. Integrate with Tavily API (tavily.com) for real results."""
    }
    return simulated_results.get("default")


def _save_note(title: str, content: str) -> str:
    timestamp = datetime.now().strftime("%H:%M:%S")
    _notes[title] = {"content": content, "saved_at": timestamp}
    return f"✅ Note saved: '{title}' at {timestamp}"


def _read_notes() -> str:
    if not _notes:
        return "No notes saved yet."
    result = "📝 **Saved Notes:**\n\n"
    for title, data in _notes.items():
        result += f"### {title} (saved at {data['saved_at']})\n{data['content']}\n\n"
    return result


def _summarize_text(text: str, max_points: int = 5) -> str:
    sentences = [s.strip() for s in text.replace('\n', '. ').split('.') if len(s.strip()) > 20]
    points = sentences[:max_points]
    if not points:
        return "Could not extract key points from the provided text."
    result = f"**Summary ({len(points)} key points):**\n"
    for i, point in enumerate(points, 1):
        result += f"{i}. {point}.\n"
    return result


def _create_task_list(goal: str, tasks: list) -> str:
    result = f"📋 **Task Plan for: {goal}**\n\n"
    for i, task in enumerate(tasks, 1):
        result += f"{'🔴' if i == 1 else '🟡' if i == 2 else '🟢'} Task {i}: {task}\n"
    result += f"\nTotal tasks: {len(tasks)}"
    return result


def _get_current_time() -> str:
    now = datetime.now()
    return f"Current date/time: {now.strftime('%A, %B %d, %Y at %I:%M %p')}"
