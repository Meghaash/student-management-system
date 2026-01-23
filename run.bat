@echo off
echo 🎓 Student Management System - Setup & Run
echo ==========================================
echo.

REM Check if virtual environment exists
if not exist "venv\" (
    echo 📦 Creating virtual environment...
    python -m venv venv
)

REM Activate virtual environment
echo 🔧 Activating virtual environment...
call venv\Scripts\activate.bat

REM Install dependencies
echo 📥 Installing dependencies...
pip install -r requirements.txt --quiet

REM Initialize database if it doesn't exist
if not exist "student_management.db" (
    echo 🗄️  Initializing database with 100 students...
    python database.py
)

REM Run the application
echo.
echo 🚀 Starting server...
echo 📱 Open browser: http://localhost:8000
echo ⏹️  Press CTRL+C to stop
echo.

python app.py
pause
