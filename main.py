import chainlit as cl
from google import genai

# Initialize Gemini API client
client = genai.Client()

@cl.on_chat_start
async def start_chat():
    await cl.Message(content="👋 Hi! Ask me anything and I'll answer.").send()

@cl.on_message
async def handle_message(message: cl.Message):
    user_question = message.content

    # Async call to Gemini API
    response = client.models.generate_content(
    model="gemini-3-flash-preview", contents=user_question
)

    # Extract the answer
    answer = response.text

    # Send the response back
    await cl.Message(content=answer).send()