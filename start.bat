@echo off
REM Expense Tracker - Startup Script for Windows

echo.
echo ===============================================
echo     Expense Tracker App - Startup Script
echo ===============================================
echo.

REM Check if venv exists
if not exist "venv\" (
    echo Creating virtual environment...
    python -m venv venv
    echo Virtual environment created!
)

REM Activate venv
echo Activating virtual environment...
call venv\Scripts\activate.bat

REM Install/update dependencies
echo Installing dependencies...
pip install -r requirements.txt -q

REM Run the app
echo.
echo ===============================================
echo     Starting Flask Application...
echo ===============================================
echo.
echo Application will run on: http://localhost:5000
echo Press Ctrl+C to stop the server
echo.

python run.py

pause
