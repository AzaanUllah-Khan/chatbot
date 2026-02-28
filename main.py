from fastapi import FastAPI
from pydantic import BaseModel
from openai import OpenAI
from dotenv import load_dotenv
import os

load_dotenv()

app = FastAPI()

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

history = [
    {"role": "system", "content": "You are a helpful assistant."}
]


class ChatRequest(BaseModel):
    message: str


def ask_llm(msg: str):
    history.append({"role": "user", "content": msg})

    res = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=history
    )

    reply = res.choices[0].message.content
    history.append({"role": "assistant", "content": reply})

    return reply


@app.post("/chat")
def chat(req: ChatRequest):
    return {"reply": ask_llm(req.message)}