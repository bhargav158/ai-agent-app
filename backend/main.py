from fastapi import FastAPI, WebSocket, WebSocketDisconnect
from fastapi.middleware.cors import CORSMiddleware
from groq import Groq
import json
import asyncio
from agent import TaskAgent
from dotenv import load_dotenv

load_dotenv()

app = FastAPI(title="AI Task Automation Agent")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

client = Groq()  # auto-reads GROQ_API_KEY from .env


@app.get("/")
def root():
    return {"status": "AI Agent API is running"}


@app.websocket("/ws/agent")
async def agent_websocket(websocket: WebSocket):
    await websocket.accept()
    try:
        while True:
            data = await websocket.receive_text()
            payload = json.loads(data)
            goal = payload.get("goal", "")

            if not goal:
                await websocket.send_text(json.dumps({"type": "error", "message": "No goal provided"}))
                continue

            agent = TaskAgent(client)
            async for event in agent.run(goal):
                await websocket.send_text(json.dumps(event))
                await asyncio.sleep(0)

    except WebSocketDisconnect:
        print("Client disconnected")
    except Exception as e:
        await websocket.send_text(json.dumps({"type": "error", "message": str(e)}))
