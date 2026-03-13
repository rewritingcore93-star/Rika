import random
import sqlite3
import openai
from gtts import gTTS
from telegram import Update, Sticker
from telegram.ext import ApplicationBuilder, MessageHandler, filters, ContextTypes

BOT_TOKEN = "enter bot token"
OPENAI_KEY = "enter your open ai key "

openai.api_key = OPENAI_KEY

# -----------------------
# DATABASE (USER MEMORY)
# -----------------------

conn = sqlite3.connect("rika_memory.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS users(
id INTEGER PRIMARY KEY,
name TEXT,
mood TEXT
)
""")

conn.commit()

# -----------------------
# STYLISH TEXT
# -----------------------

def stylish(text):
    return f"""
✨🌸  R I K A  🌸✨

{text}

💫 ~ Your Drama Queen Friend
"""

# -----------------------
# MOOD DETECTION
# -----------------------

def detect_mood(text):

    text = text.lower()
