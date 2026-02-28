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
    response = await client.chat.completions.create(
        model="gemini-1.5",
        messages=[
            {"role": "system", "content": "You are a helpful assistant."},
            {"role": "user", "content": user_question}
        ]
    )

    # Extract the answer
    answer = response.choices[0].message.content

    # Send the response back
    await cl.Message(content=answer).send()