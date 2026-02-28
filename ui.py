import chainlit as cl
import requests

API = "http://127.0.0.1:8000/"


@cl.on_chat_start
async def start():
    await cl.Message("Hi 👋 Ask me anything!").send()


@cl.on_message
async def main(message: cl.Message):
    res = requests.post(API, json={"message": message.content})
    reply = res.json()["reply"]

    await cl.Message(content=reply).send()