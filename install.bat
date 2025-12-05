@echo off
echo 🌐 Installing Recursive Web Crawler...
echo ======================================

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo ❌ Python is not installed. Please install Python 3.7+ first.
    pause
    exit /b 1
)

echo ✅ Python found: 
python --version

REM Check if pip is installed
pip --version >nul 2>&1
if errorlevel 1 (
    echo ❌ pip is not installed. Please install pip first.
    pause
    exit /b 1
)

echo ✅ pip found:
pip --version

REM Install Python dependencies
echo 📦 Installing Python dependencies...
pip install -r requirements.txt

if errorlevel 1 (
    echo ❌ Failed to install Python dependencies
    pause
    exit /b 1
)

echo ✅ Python dependencies installed successfully

REM Install Playwright browsers
echo 🎭 Installing Playwright browsers...
python -m playwright install chromium

if errorlevel 1 (
    echo ❌ Failed to install Playwright browsers
    pause
    exit /b 1
)

echo ✅ Playwright browsers installed successfully

REM Create output directory
echo 📁 Creating output directory...
if not exist output mkdir output

echo.
echo 🎉 Installation completed successfully!
echo.
echo Usage:
echo   Interactive mode: python main.py
echo   Command line: python main.py -u https://example.com -d 3
echo.
echo For more information, see README.md
pause
