# Telegram Echo & Banned Words Warning Bot

This is a Telegram Bot developed in Python using the python-telegram-bot library.
It is designed to enhance group chat moderation by automatically detecting and responding to banned words defined by the admin in a simple .txt file.
The bot monitors every message and provides users with real-time warnings.

---
# Features

1. Responds to /start and /help commands.

2. Replies to "hi" and "bye" with simple text responses.

3. Echoes any other text message back to the sender.

4. Scans messages for banned words defined in an external file (a.txt).

5. Sends a warning message if a banned word is detected.

---
# Requirements
`bash`
- you must create venv by using:
    - python -m venv .venv


- and active it by using:
  - .venv\scripts\activate


- pip install python-telegram-bot


- pip install nest_asyncio


- pip install python-telegram-bot nest_asyncio


- import: 
```python
import logging
import asyncio
import nest_asyncio
from telegram import ForceReply, Update
import requests
from telegram.ext import Application, CommandHandler, ContextTypes, MessageHandler, filters
```
---
# Setup

1. Create a new bot via @BotFather and copy the bot token.


2. Replace the placeholder your-token in the script with your real token:
` TOKEN = "your-token"` 


3. Create a.txt and add your banned words (one per line).

---
## Getting Started
make sure your .venv being active.

Run the script in terminal:

`python bot.py`

You should see:

✅ ربات در حال اجراست...


---
### Notes

Messages are only checked if they are plain text and not commands.

You can expand this bot by adding features like user mute, warning counters, or database storage.
