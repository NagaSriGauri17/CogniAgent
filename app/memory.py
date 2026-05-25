from pymongo import MongoClient
from datetime import datetime

client = MongoClient("mongodb://localhost:27017/")
db = client["cognigent"]
sessions = db["sessions"]

def get_history(session_id: str) -> list:
    session = sessions.find_one({"session_id": session_id})
    if session:
        return session.get("history", [])
    return []

def save_message(session_id: str, user: str, assistant: str, emotion: str, cognitive_load: str):
    sessions.update_one(
        {"session_id": session_id},
        {
            "$push": {
                "history": {
                    "user": user,
                    "assistant": assistant,
                    "emotion": emotion,
                    "cognitive_load": cognitive_load,
                    "timestamp": datetime.utcnow().isoformat()
                }
            },
            "$setOnInsert": {"session_id": session_id, "created_at": datetime.utcnow().isoformat()}
        },
        upsert=True
    )