#!/bin/bash

echo "========================================"
echo "   Business Transcriber - Startup"
echo "========================================"
echo

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "ERROR: Python 3 is not installed or not in PATH"
    echo "Please install Python 3.8 or higher"
    exit 1
fi

echo "Python found. Starting Business Transcriber..."
echo

# Create virtual environment if it doesn't exist
if [ ! -d "venv" ]; then
    echo "Creating virtual environment..."
    python3 -m venv venv
fi

# Activate virtual environment
echo "Activating virtual environment..."
source venv/bin/activate

# Install dependencies
echo "Installing dependencies..."
pip install -r requirements.txt

# Start the application
echo
echo "Starting Business Transcriber..."
echo "Backend: http://localhost:5000"
echo "Frontend: http://localhost:8000"
echo
echo "Press Ctrl+C to stop the application"
echo

python3 run.py 