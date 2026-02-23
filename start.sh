#!/bin/bash
# Expense Tracker - Startup Script for macOS/Linux

echo ""
echo "==============================================="
echo "     Expense Tracker App - Startup Script"
echo "==============================================="
echo ""

# Check if venv exists
if [ ! -d "venv" ]; then
    echo "Creating virtual environment..."
    python3 -m venv venv
    echo "Virtual environment created!"
fi

# Activate venv
echo "Activating virtual environment..."
source venv/bin/activate

# Install/update dependencies
echo "Installing dependencies..."
pip install -r requirements.txt -q

# Run the app
echo ""
echo "==============================================="
echo "     Starting Flask Application..."
echo "==============================================="
echo ""
echo "Application will run on: http://localhost:5000"
echo "Press Ctrl+C to stop the server"
echo ""

python run.py
