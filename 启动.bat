@echo off
title Auto Key Press Script
echo ========================================
echo   Auto Key Press Script - Launcher
echo ========================================
echo.

REM Check Python installation
python --version >nul 2>&1
if errorlevel 1 (
    echo [ERROR] Python not found! Please install Python 3.7+ first.
    echo Download: https://www.python.org/downloads/
    echo.
    echo IMPORTANT: Check "Add Python to PATH" during installation!
    echo.
    echo Press any key to open CMD...
    pause >nul
    cmd
    goto :eof
)
echo [OK] Python detected
python --version
echo.

REM Check dependencies
echo [INFO] Checking dependencies...
python -c "import cv2, pyautogui, numpy, mss" >nul 2>&1
if errorlevel 1 (
    echo [WARN] Missing dependencies, installing now...
    echo.
    pip install -r requirements.txt -i https://pypi.tuna.tsinghua.edu.cn/simple
    if errorlevel 1 (
        echo.
        echo [ERROR] Dependency installation failed!
        echo Please run manually: pip install -r requirements.txt
        echo.
        echo Press any key to open CMD...
        pause >nul
        cmd
        goto :eof
    )
    echo.
    echo [OK] Dependencies installed!
    echo.
) else (
    echo [OK] All dependencies already installed
    echo.
)

REM Check templates folder
if not exist "templates" (
    echo [WARN] templates folder not found, creating...
    mkdir templates
    echo [INFO] Please put template images into templates folder and restart
    echo.
    echo Press any key to open CMD...
    pause >nul
    cmd
    goto :eof
)

echo [INFO] Starting program...
echo.
echo ========================================
echo.

python main.py

echo.
echo ========================================
echo Program exited, you are now in CMD. Type "python main.py" to restart.
echo ========================================
echo.
cmd
