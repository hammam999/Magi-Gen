#!/bin/bash

# Magi-Gen Run Script
echo "🚀 Starting Magi-Gen Application..."

# Check if virtual environment exists
if [ ! -d "venv" ]; then
    echo "📦 Creating virtual environment..."
    python3 -m venv venv
fi

# Activate virtual environment
source venv/bin/activate

# Install dependencies if needed
if [ ! -f ".installed" ]; then
    echo "📥 Installing dependencies..."
    pip install --upgrade pip
    pip install -r requirements.txt
    touch .installed
fi

# Check for .env file
if [ ! -f ".env" ]; then
    echo "⚠️  Warning: .env file not found!"
    echo "📝 Please copy .env.example to .env and add your GEMINI_API_KEY"
    cp .env.example .env
    echo "Opening .env file for editing..."
    ${EDITOR:-nano} .env
fi

# Create necessary directories
mkdir -p logs
mkdir -p data/vector_db
mkdir -p generated

# Run the application
echo "🤖 Launching Magi-Gen..."
python main.py

# Deactivate virtual environment on exit
deactivate
