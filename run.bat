@echo off
echo ====================================
echo  Driver Alert System - Setup & Run
echo ====================================
echo.

:: Check Python
python --version >nul 2>&1
IF %ERRORLEVEL% NEQ 0 (
    echo ERROR: Python not found! Please install Python 3.9 or 3.10 from https://python.org
    pause
    exit /b
)

:: Create virtual environment if not exists
IF NOT EXIST "venv" (
    echo [1/3] Creating virtual environment...
    python -m venv venv
) ELSE (
    echo [1/3] Virtual environment already exists, skipping...
)

:: Activate and install
echo [2/3] Installing dependencies (this may take a few minutes on first run)...
call venv\Scripts\activate.bat
pip install -r requirements.txt --quiet

:: Run the app
echo [3/3] Starting Drowsiness Detector...
echo.
echo >> Press Q in the camera window to quit <<
echo.
python Drowsiness_detection.py

pause
