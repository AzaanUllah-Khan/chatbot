import chainlit as cl
from google import genai
import os
import subprocess
import webbrowser

# Initialize Gemini API client
client = genai.Client()

@cl.on_chat_start
async def start_chat():
    await cl.Message(content="👋 Hi! Ask me anything and I'll answer.").send()


def open_google_chrome():
    """Launch Google Chrome pointing at google.com.
    Tries common Windows install locations first, falls back to default browser.

    Returns:
        str: "chrome" if Chrome was launched, "default" otherwise.
    """
    paths = [
        r"C:\Program Files\Google\Chrome\Application\chrome.exe",
        r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
    ]
    for p in paths:
        if os.path.exists(p):
            # open in new process so chatbot can continue
            subprocess.Popen([p, "https://www.google.com"])
            return "chrome"
    # fallback to whatever the default browser is
    webbrowser.open("https://www.google.com")
    return "default"


def open_notepad():
    """Launch Windows Notepad."""
    try:
        subprocess.Popen(["notepad.exe"])
        return True
    except Exception:
        return False


def open_whatsapp():
    """Open WhatsApp Web in default browser."""
    webbrowser.open("https://web.whatsapp.com")
    return True


def open_spotify():
    """Launch Spotify desktop if available, otherwise open web player."""
    paths = [
        r"C:\Users\%USERNAME%\AppData\Roaming\Spotify\Spotify.exe",
        r"C:\Program Files\Spotify\Spotify.exe",
        r"C:\Program Files (x86)\Spotify\Spotify.exe",
    ]
    for p in paths:
        if os.path.exists(os.path.expandvars(p)):
            subprocess.Popen([os.path.expandvars(p)])
            return "spotify_app"
    webbrowser.open("https://open.spotify.com")
    return "spotify_web"


@cl.on_message
async def handle_message(message: cl.Message):
    user_question = message.content

    # check for built-in commands
    cmd = user_question.strip().lower()
    if cmd == "open google":
        result = open_google_chrome()
        if result == "chrome":
            await cl.Message(content="🔍 Opening Google Chrome...").send()
        else:
            await cl.Message(content="⚠️ Chrome not found; opened default browser instead.").send()
        return
    elif cmd == "open notebook":
        success = open_notepad()
        if success:
            await cl.Message(content="📝 Opening Notepad...").send()
        else:
            await cl.Message(content="⚠️ Could not launch Notepad.").send()
        return
    elif cmd == "open whatsapp":
        open_whatsapp()
        await cl.Message(content="💬 Opening WhatsApp Web...").send()
        return
    elif cmd == "open spotify":
        res = open_spotify()
        if res == "spotify_app":
            await cl.Message(content="🎧 Launching Spotify app...").send()
        else:
            await cl.Message(content="🎧 Spotify app not found; opened web player.").send()
        return

    # Async call to Gemini API
    response = client.models.generate_content(
    model="gemini-3-flash-preview", contents=user_question
)

    # Extract the answer
    answer = response.text

    # Send the response back
    await cl.Message(content=answer).send()