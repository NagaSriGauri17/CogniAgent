from langchain_groq import ChatGroq
from langchain_core.messages import HumanMessage, SystemMessage
from dotenv import load_dotenv
import os

load_dotenv()

llm = ChatGroq(
    model="llama-3.1-8b-instant",
    api_key=os.getenv("GROQ_API_KEY"),
    temperature=0.7
)

def detect_emotion(text: str) -> str:
    keywords_stressed = ["stressed", "anxious", "worried", "overwhelmed", "tired", "exhausted"]
    keywords_happy = ["happy", "excited", "great", "amazing", "good", "fantastic"]
    keywords_confused = ["confused", "lost", "don't understand", "unclear", "help"]

    text_lower = text.lower()
    if any(w in text_lower for w in keywords_stressed):
        return "stressed"
    elif any(w in text_lower for w in keywords_happy):
        return "happy"
    elif any(w in text_lower for w in keywords_confused):
        return "confused"
    return "neutral"

def detect_cognitive_load(text: str) -> str:
    if len(text.split()) > 50:
        return "high"
    elif len(text.split()) > 20:
        return "medium"
    return "low"

def get_system_prompt(emotion: str, cognitive_load: str) -> str:
    base = "You are CogniAgent, a helpful AI companion that adapts to the user's emotional and cognitive state."

    if emotion == "stressed":
        base += " The user seems stressed. Be calm, reassuring, and keep responses short and clear."
    elif emotion == "happy":
        base += " The user is in a good mood. Be warm, enthusiastic, and engaging."
    elif emotion == "confused":
        base += " The user seems confused. Be extra clear, use simple language, and break things down step by step."
    else:
        base += " Be friendly, helpful, and professional."

    if cognitive_load == "high":
        base += " Keep your response concise — the user has a lot on their mind."

    return base

def chat(user_message: str, history: list) -> dict:
    emotion = detect_emotion(user_message)
    cognitive_load = detect_cognitive_load(user_message)
    system_prompt = get_system_prompt(emotion, cognitive_load)

    messages = [SystemMessage(content=system_prompt)]
    for msg in history:
        messages.append(HumanMessage(content=msg["user"]))
        messages.append(SystemMessage(content=msg["assistant"]))
    messages.append(HumanMessage(content=user_message))

    response = llm.invoke(messages)

    return {
        "response": response.content,
        "emotion": emotion,
        "cognitive_load": cognitive_load
    }