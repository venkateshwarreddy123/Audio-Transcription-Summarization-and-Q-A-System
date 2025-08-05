#!/usr/bin/env python3
"""
Business Transcriber - Startup Script
This script serves the HTML frontend and runs the Flask backend
"""

import os
import sys
import subprocess
import threading
import time
import webbrowser
from pathlib import Path

def check_dependencies():
    """Check if required dependencies are installed"""
    print("🔍 Checking dependencies...")
    
    # Check Python version
    if sys.version_info < (3, 8):
        print("❌ Python 3.8 or higher is required")
        return False
    
    # Check if requirements.txt exists
    if not os.path.exists('requirements.txt'):
        print("❌ requirements.txt not found")
        return False
    
    # Check if app.py exists
    if not os.path.exists('app.py'):
        print("❌ app.py not found")
        return False
    
    print("✅ Dependencies check passed")
    return True

def install_python_dependencies():
    """Install Python dependencies"""
    print("📦 Installing Python dependencies...")
    try:
        subprocess.run([sys.executable, '-m', 'pip', 'install', '-r', 'requirements.txt'], 
                      check=True, capture_output=True)
        print("✅ Python dependencies installed")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ Failed to install Python dependencies: {e}")
        return False

def start_flask_server():
    """Start the Flask backend server"""
    print("🚀 Starting Flask backend server...")
    try:
        # Set environment variables
        os.environ['FLASK_ENV'] = 'development'
        
        # Import and run Flask app
        from app import app
        app.run(debug=True, host='0.0.0.0', port=5000, use_reloader=False)
    except Exception as e:
        print(f"❌ Failed to start Flask server: {e}")
        return False

def serve_html_frontend():
    """Serve the HTML frontend using Python's built-in HTTP server"""
    print("🌐 Starting HTML frontend server...")
    try:
        # Change to the directory containing index.html
        os.chdir('.')
        
        # Start HTTP server
        subprocess.run([sys.executable, '-m', 'http.server', '8000'], 
                      check=True, capture_output=True)
    except subprocess.CalledProcessError as e:
        print(f"❌ Failed to start HTML server: {e}")
        return False

def open_browser():
    """Open the application in the default browser"""
    time.sleep(3)  # Wait for servers to start
    print("🌍 Opening application in browser...")
    try:
        webbrowser.open('http://localhost:8000')
        print("✅ Browser opened successfully")
    except Exception as e:
        print(f"⚠️ Could not open browser automatically: {e}")
        print("Please manually open: http://localhost:8000")

def main():
    """Main function to start the application"""
    print("🎯 Business Transcriber - Starting Application")
    print("=" * 50)
    
    # Check dependencies
    if not check_dependencies():
        print("❌ Dependency check failed. Please ensure all files are present.")
        return
    
    # Install Python dependencies
    if not install_python_dependencies():
        print("❌ Failed to install dependencies. Please check your Python environment.")
        return
    
    print("\n🎉 Starting Business Transcriber...")
    print("📝 Backend will be available at: http://localhost:5000")
    print("🌐 Frontend will be available at: http://localhost:8000")
    print("=" * 50)
    
    # Start Flask server in a separate thread
    flask_thread = threading.Thread(target=start_flask_server, daemon=True)
    flask_thread.start()
    
    # Start HTML server in a separate thread
    html_thread = threading.Thread(target=serve_html_frontend, daemon=True)
    html_thread.start()
    
    # Open browser
    browser_thread = threading.Thread(target=open_browser, daemon=True)
    browser_thread.start()
    
    try:
        print("\n✅ Application started successfully!")
        print("🔄 Press Ctrl+C to stop the application")
        
        # Keep the main thread alive
        while True:
            time.sleep(1)
            
    except KeyboardInterrupt:
        print("\n🛑 Shutting down Business Transcriber...")
        print("👋 Goodbye!")

if __name__ == "__main__":
    main() 