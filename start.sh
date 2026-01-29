#!/bin/bash

# LangChain Learning App - Quick Start Script
# This script sets up and runs the Streamlit application

echo "🦜 LangChain Learning App - Quick Start"
echo "========================================"
echo ""

# Check Python version
echo "📋 Checking Python version..."
if command -v python3 &> /dev/null; then
    PYTHON_CMD="python3"
    echo "✅ Found Python: $(python3 --version)"
elif command -v python &> /dev/null; then
    PYTHON_CMD="python"
    echo "✅ Found Python: $(python --version)"
else
    echo "❌ Python not found! Please install Python 3.9 or higher."
    exit 1
fi

echo ""

# Check if virtual environment exists
if [ ! -d "venv" ]; then
    echo "📦 Creating virtual environment..."
    $PYTHON_CMD -m venv venv
    echo "✅ Virtual environment created!"
else
    echo "✅ Virtual environment already exists"
fi

echo ""

# Activate virtual environment
echo "🔄 Activating virtual environment..."
source venv/bin/activate

echo ""

# Install dependencies
echo "📥 Installing dependencies..."
pip install -q --upgrade pip
pip install -q -r requirements.txt

echo "✅ Dependencies installed!"
echo ""

# Check for .env file
if [ ! -f ".env" ]; then
    echo "⚠️  No .env file found!"
    echo "📝 Creating .env from template..."
    cp .env.example .env
    echo ""
    echo "⚙️  IMPORTANT: Please edit .env and add your OpenAI API key:"
    echo "   OPENAI_API_KEY=sk-your-key-here"
    echo ""
    read -p "Press Enter after you've added your API key, or press Ctrl+C to exit and add it later..."
else
    echo "✅ .env file found"
fi

echo ""
echo "🚀 Starting Streamlit application..."
echo ""
echo "📱 The app will open in your browser at: http://localhost:8501"
echo "   If it doesn't open automatically, click the link above"
echo ""
echo "💡 Tips:"
echo "   - Go to Settings page first to configure your API key"
echo "   - Use Ctrl+C to stop the server"
echo ""
echo "========================================"
echo ""

# Run Streamlit
streamlit run app.py
