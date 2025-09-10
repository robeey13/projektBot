@echo off
echo CS2 Trade-Up Bot - Automatic Mode
echo ==================================

echo Choose your option:
echo 1. Quick Search (Find profitable trade-ups immediately)
echo 2. Automatic Bot (Continuous searching with custom settings)
echo 3. Manual Mode (Interactive trade-up calculator)
echo.

set /p choice="Enter your choice (1, 2, or 3): "

if "%choice%"=="1" (
    echo.
    echo Starting Quick Search...
    .\.venv\Scripts\python.exe quick_search.py
) else if "%choice%"=="2" (
    echo.
    echo Starting Automatic Bot...
    .\.venv\Scripts\python.exe auto_bot.py
) else if "%choice%"=="3" (
    echo.
    echo Starting Manual Mode...
    .\.venv\Scripts\python.exe main.py
) else (
    echo Invalid choice. Starting Quick Search...
    .\.venv\Scripts\python.exe quick_search.py
)

echo.
pause
