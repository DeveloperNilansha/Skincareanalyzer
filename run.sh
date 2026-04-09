#!/bin/bash
# SkinCare Analyzer - Development Server Startup Script

echo "╔══════════════════════════════════════════════════════════╗"
echo "║   SkinCare Analyzer - Starting Development Server        ║"
echo "╚══════════════════════════════════════════════════════════╝"

# Check if virtual environment exists
if [ ! -d "venv" ]; then
    echo "❌ Virtual environment not found!"
    echo "Please run setup.py first or create venv manually"
    exit 1
fi

# Activate virtual environment
echo "📦 Activating virtual environment..."
source venv/bin/activate

# Check for database
if [ ! -f "db.sqlite3" ]; then
    echo "⚠️  Database not found. Creating..."
    python manage.py migrate
fi

echo ""
echo "✅ Starting Django development server..."
echo "📱 Access the application at: http://127.0.0.1:8000/"
echo "🔐 Admin panel at: http://127.0.0.1:8000/admin/"
echo ""
echo "Press CTRL+C to stop the server"
echo ""

python manage.py runserver
