#!/bin/bash

# Web Crawler Installation Script
echo "🌐 Installing Recursive Web Crawler..."
echo "======================================"

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 is not installed. Please install Python 3.7+ first."
    exit 1
fi

echo "✅ Python 3 found: $(python3 --version)"

# Check if pip is installed
if ! command -v pip3 &> /dev/null; then
    echo "❌ pip3 is not installed. Please install pip first."
    exit 1
fi

echo "✅ pip3 found: $(pip3 --version)"

# Install Python dependencies
echo "📦 Installing Python dependencies..."
pip3 install -r requirements.txt

if [ $? -eq 0 ]; then
    echo "✅ Python dependencies installed successfully"
else
    echo "❌ Failed to install Python dependencies"
    exit 1
fi

# Install Playwright browsers
echo "🎭 Installing Playwright browsers..."
python3 -m playwright install chromium

if [ $? -eq 0 ]; then
    echo "✅ Playwright browsers installed successfully"
else
    echo "❌ Failed to install Playwright browsers"
    exit 1
fi

# Create output directory
echo "📁 Creating output directory..."
mkdir -p output

# Make the script executable
chmod +x main.py

echo ""
echo "🎉 Installation completed successfully!"
echo ""
echo "Usage:"
echo "  Interactive mode: python3 main.py"
echo "  Command line: python3 main.py -u https://example.com -d 3"
echo ""
echo "For more information, see README.md"
