# CogniAgent — Agentic AI Companion

A multi-turn conversational AI companion that infers emotional and cognitive state from user inputs and adapts its responses accordingly.

## Tech Stack
Python · FastAPI · LangChain · Groq (LLaMA 3.1) · MongoDB · HTML/CSS/JS

## Features
- Emotional state detection (happy, stressed, confused, neutral)
- Cognitive load inference (high, medium, low)
- Adaptive tone and responses based on detected state
- Persistent session memory via MongoDB
- Clean chat UI with real-time emotion display

## Run Locally
```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```
