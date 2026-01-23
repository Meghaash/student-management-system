#!/bin/bash

echo "🎓 Student Management System - Setup & Run"
echo "=========================================="
echo ""

# Check if virtual environment exists
if [ ! -d "venv" ]; then
    echo "📦 Creating virtual environment..."
    python3 -m venv venv
fi

# Activate virtual environment
echo "🔧 Activating virtual environment..."
source venv/bin/activate

# Install dependencies
echo "📥 Installing dependencies..."
pip install -r requirements.txt --quiet

# Initialize database if it doesn't exist
if [ ! -f "student_management.db" ]; then
    echo "🗄️  Initializing database with 100 students..."
    python database.py
fi

# Run the application
echo ""
echo "🚀 Starting server..."
echo "📱 Open browser: http://localhost:8000"
echo "⏹️  Press CTRL+C to stop"
echo ""

python app.py
