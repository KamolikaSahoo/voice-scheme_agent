import sys, os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from fastapi import FastAPI
from agent.planner import plan
from agent.executor import execute
from agent.evaluator import evaluate
from memory.memory_store import MemoryStore
from stt.stt import speech_to_text
from tts.tts import text_to_speech

app = FastAPI()
memory = MemoryStore()

@app.post("/voice")
def voice_agent(text: str | None = None):
    if text:
        user_text = text
    else:
        user_text = speech_to_text()
    memory.add_user_input(user_text)

    steps = plan(user_text, memory)
    result = execute(steps, memory)
    response = evaluate(result, memory)

    text_to_speech(response)
    return {"response": response}
