#!/bin/bash

# Run script for Zalo Bot
echo "🤖 Starting Zalo Bot..."

# Check if virtual environment exists
if [ ! -d ".venv" ]; then
    echo "❌ Virtual environment not found!"
    echo "Please run './setup.sh' first to set up the environment."
    exit 1
fi

# Check if .env file exists
if [ ! -f ".env" ]; then
    echo "❌ .env file not found!"
    echo "Please create a .env file with:"
    echo "  ZALO_BOT_TOKEN=your_token_here"
    echo "  GEMINI_API_KEY=your_gemini_key_here"
    exit 1
fi

# Run the bot
echo "🚀 Launching bot..."
.venv/bin/python bot.py
