@echo off
REM SkinCare Analyzer - Development Server Startup Script (Windows)

echo.
echo ╔══════════════════════════════════════════════════════════╗
echo ║   SkinCare Analyzer - Starting Development Server        ║
echo ╚══════════════════════════════════════════════════════════╝
echo.

REM Check if virtual environment exists
if not exist "venv\" (
    echo ❌ Virtual environment not found!
    echo Please run setup.py first or create venv manually
    pause
    exit /b 1
)

REM Activate virtual environment
echo 📦 Activating virtual environment...
call venv\Scripts\activate.bat

REM Check for database
if not exist "db.sqlite3" (
    echo ⚠️  Database not found. Creating...
    python manage.py migrate
)

echo.
echo ✅ Starting Django development server...
echo 📱 Access the application at: http://127.0.0.1:8000/
echo 🔐 Admin panel at: http://127.0.0.1:8000/admin/
echo.
echo Press CTRL+C to stop the server
echo.

python manage.py runserver

pause
