@echo off
echo CS2 Trade-Up Bot - Quick Start
echo ==============================

echo Checking Python installation...
python --version >nul 2>&1
if errorlevel 1 (
    echo Error: Python is not installed or not in PATH
    echo Please install Python 3.8+ from https://python.org
    pause
    exit /b 1
)

echo Installing dependencies...
pip install -r requirements.txt
if errorlevel 1 (
    echo Error installing dependencies
    pause
    exit /b 1
)

echo Setting up database...
python setup.py
if errorlevel 1 (
    echo Error during setup
    pause
    exit /b 1
)

echo.
echo Setup complete! Starting the bot...
echo.
python main.py

pause
