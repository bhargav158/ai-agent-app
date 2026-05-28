import json
import asyncio
from datetime import datetime
from groq import Groq
from tools import TOOLS, execute_tool
from dotenv import load_dotenv

load_dotenv()

# Convert Anthropic-style tool definitions to OpenAI/Groq style
def convert_tools_for_groq(tools):
    groq_tools = []
    for tool in tools:
        groq_tools.append({
            "type": "function",
            "function": {
                "name": tool["name"],
                "description": tool["description"],
                "parameters": tool["input_schema"]
            }
        })
    return groq_tools


SYSTEM_PROMPT = """You are an autonomous AI productivity agent. When given a high-level goal, you:
1. Break it down into clear sub-tasks
2. Execute each sub-task using available tools
3. Track and report your progress
4. Synthesize results into a final summary

Always think step by step. Use tools to gather information, save notes, and complete tasks.
Be concise in your thoughts. After completing all tasks, provide a clear final summary."""

GROQ_TOOLS = convert_tools_for_groq(TOOLS)


class TaskAgent:
    def __init__(self, client: Groq):
        self.client = client
        self.messages = []
        self.task_counter = 0

    async def run(self, goal: str):
        """Main agentic loop - yields events to stream to frontend."""
        self.messages = [
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": goal}
        ]

        yield {"type": "start", "goal": goal, "timestamp": datetime.now().isoformat()}

        max_iterations = 10
        iteration = 0

        while iteration < max_iterations:
            iteration += 1

            yield {"type": "thinking", "message": f"Iteration {iteration}: Calling Groq..."}
            await asyncio.sleep(0.1)

            # Call Groq API
            response = self.client.chat.completions.create(
                model="llama3-groq-70b-8192-tool-use-preview",
                messages=self.messages,
                tools=GROQ_TOOLS,
                tool_choice="auto",
                max_tokens=2048,
            )

            message = response.choices[0].message
            finish_reason = response.choices[0].finish_reason

            # Stream assistant thought
            if message.content and message.content.strip():
                yield {
                    "type": "thought",
                    "message": message.content,
                    "iteration": iteration
                }
                await asyncio.sleep(0.05)

            # Clean stop - we're done
            if finish_reason == "stop":
                final_text = message.content or "Agent completed the task."
                yield {"type": "done", "summary": final_text}
                break

            # Handle tool calls
            if finish_reason == "tool_calls" and message.tool_calls:
                # Add assistant message with tool calls to history
                self.messages.append({
                    "role": "assistant",
                    "content": message.content or "",
                    "tool_calls": [
                        {
                            "id": tc.id,
                            "type": "function",
                            "function": {
                                "name": tc.function.name,
                                "arguments": tc.function.arguments
                            }
                        }
                        for tc in message.tool_calls
                    ]
                })

                # Execute each tool call
                for tool_call in message.tool_calls:
                    self.task_counter += 1
                    tool_name = tool_call.function.name

                    try:
                        tool_input = json.loads(tool_call.function.arguments)
                    except json.JSONDecodeError:
                        tool_input = {}

                    yield {
                        "type": "tool_call",
                        "tool": tool_name,
                        "input": tool_input,
                        "task_id": self.task_counter
                    }
                    await asyncio.sleep(0.2)

                    result = execute_tool(tool_name, tool_input)

                    yield {
                        "type": "tool_result",
                        "tool": tool_name,
                        "result": result,
                        "task_id": self.task_counter
                    }
                    await asyncio.sleep(0.1)

                    # Add tool result to messages
                    self.messages.append({
                        "role": "tool",
                        "tool_call_id": tool_call.id,
                        "content": result
                    })

            else:
                final_text = message.content or "Agent completed."
                yield {"type": "done", "summary": final_text}
                break

        if iteration >= max_iterations:
            yield {"type": "done", "summary": "Max iterations reached. Agent stopped."}
