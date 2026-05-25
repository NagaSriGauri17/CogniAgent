from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from pydantic import BaseModel
from app.agent import chat
from app.memory import get_history, save_message
import uuid

app = FastAPI(title="CogniAgent - Agentic AI Companion")

class ChatRequest(BaseModel):
    session_id: str = ""
    message: str

@app.post("/chat")
def chat_endpoint(request: ChatRequest):
    session_id = request.session_id or str(uuid.uuid4())
    history = get_history(session_id)
    result = chat(request.message, history)
    save_message(
        session_id=session_id,
        user=request.message,
        assistant=result["response"],
        emotion=result["emotion"],
        cognitive_load=result["cognitive_load"]
    )
    return {
        "session_id": session_id,
        "response": result["response"],
        "emotion": result["emotion"],
        "cognitive_load": result["cognitive_load"]
    }

@app.get("/", response_class=HTMLResponse)
def home():
    with open("app/templates/index.html") as f:
        return f.read()