@echo off
title Muthu Voice Assistant
color 0A
echo ============================================
echo        MUTHU VOICE ASSISTANT
echo ============================================
echo.

:: Use Python 3.13 (required — 3.14 is too new for audio packages)
py -3.13 --version >nul 2>&1
if errorlevel 1 (
    echo [ERROR] Python 3.13 not found.
    echo Please install Python 3.13 from https://python.org/downloads
    pause
    exit /b 1
)

:: Check if dependencies are installed
py -3.13 -c "import speech_recognition" >nul 2>&1
if errorlevel 1 (
    echo Installing dependencies on Python 3.13. Please wait...
    py -3.13 -m pip install -r requirements.txt
    if errorlevel 1 (
        echo [ERROR] Failed to install dependencies.
        pause
        exit /b 1
    )
    echo Dependencies installed successfully!
)

echo Starting Muthu...
echo.
py -3.13 run.py
pause
