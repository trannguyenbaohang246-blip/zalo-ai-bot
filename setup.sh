#!/bin/bash

# Setup script for Zalo Bot - Creates venv and installs dependencies
echo "🔧 Setting up Zalo Bot environment..."

# Use Python 3.11 for better compatibility
PYTHON_BIN="/opt/homebrew/bin/python3.11"

# Fallback to python3 if 3.11 is not available
if [ ! -f "$PYTHON_BIN" ]; then
    echo "⚠️  Python 3.11 not found, using default python3"
    PYTHON_BIN="python3"
fi

# Check if virtual environment exists
if [ -d ".venv" ]; then
    echo "⚠️  Virtual environment already exists"
    read -p "Do you want to recreate it? (y/N): " -n 1 -r
    echo
    if [[ $REPLY =~ ^[Yy]$ ]]; then
        echo "🗑️  Removing old virtual environment..."
        rm -rf .venv
    else
        echo "ℹ️  Keeping existing virtual environment"
    fi
fi

# Create virtual environment if it doesn't exist
if [ ! -d ".venv" ]; then
    echo "📦 Creating virtual environment with $PYTHON_BIN..."
    $PYTHON_BIN -m venv .venv

    if [ $? -ne 0 ]; then
        echo "❌ Failed to create virtual environment!"
        echo "Please make sure Python 3.11 is installed: brew install python@3.11"
        exit 1
    fi
    echo "✅ Virtual environment created"
fi

# Install/update dependencies
echo "📥 Installing dependencies..."
.venv/bin/pip install --upgrade pip
.venv/bin/pip install -r requirements.txt

if [ $? -eq 0 ]; then
    echo "✅ Dependencies installed successfully"
else
    echo "❌ Failed to install dependencies"
    exit 1
fi

# Check if .env file exists
if [ ! -f ".env" ]; then
    echo ""
    echo "⚠️  Warning: .env file not found!"
    echo "Please create a .env file with:"
    echo "  ZALO_BOT_TOKEN=your_token_here"
    echo "  GEMINI_API_KEY=your_gemini_key_here"
else
    echo "✅ .env file found"
fi

echo ""
echo "🎉 Setup complete! Run './run_bot.sh' to start the bot."
