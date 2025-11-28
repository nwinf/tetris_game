#!/bin/bash

# Tetris Game Launcher
# This script activates the virtual environment and runs the Tetris game

echo "🎮 Starting Tetris Game..."
echo "Loading..."

# Check if virtual environment exists
if [ ! -d "venv" ]; then
    echo "❌ Virtual environment not found!"
    echo "Please run: python3 -m venv venv"
    echo "Then run: source venv/bin/activate && pip install -r requirements.txt"
    exit 1
fi

# Activate virtual environment and run the game
source venv/bin/activate
python tetris.py 