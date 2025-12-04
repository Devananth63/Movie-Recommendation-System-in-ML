#!/usr/bin/env python3
"""
Start the Movie Recommendation System Web Application
This script installs Flask if needed and starts the web server
"""

import subprocess
import sys
import os

def install_flask():
    """Install Flask if not already installed"""
    try:
        import flask
        print("✅ Flask is already installed")
        return True
    except ImportError:
        print("📦 Installing Flask...")
        try:
            subprocess.check_call([sys.executable, "-m", "pip", "install", "flask"])
            print("✅ Flask installed successfully")
            return True
        except subprocess.CalledProcessError:
            print("❌ Failed to install Flask")
            return False

def start_web_app():
    """Start the web application"""
    print("🎬 Starting Movie Recommendation System Web App...")
    print("=" * 60)
    
    # Install Flask if needed
    if not install_flask():
        print("❌ Cannot start web app without Flask")
        return
    
    # Start the Flask app
    try:
        print("🚀 Launching web server...")
        print("📱 Open your browser and go to: http://localhost:5000")
        print("🎉 Enjoy your Movie Recommendation System!")
        print("\nPress Ctrl+C to stop the server")
        print("=" * 60)
        
        # Import and run the app
        from app import app
        app.run(debug=True, host='0.0.0.0', port=5000)
        
    except KeyboardInterrupt:
        print("\n👋 Web server stopped. Thanks for using the Movie Recommendation System!")
    except Exception as e:
        print(f"❌ Error starting web app: {e}")

if __name__ == "__main__":
    start_web_app()

