#!/usr/bin/env python3
"""
Movie Recommendation System - Startup Script
Choose how you want to run the system
"""

import os
import sys
import subprocess

def print_banner():
    """Print the welcome banner"""
    print("🎬" + "=" * 60 + "🎬")
    print("    MOVIE RECOMMENDATION SYSTEM - STARTUP MENU")
    print("🎬" + "=" * 60 + "🎬")
    print()

def show_menu():
    """Show the main menu options"""
    print("Choose how you want to run the Movie Recommendation System:")
    print()
    print("1. 🌐 Web Application (Recommended)")
    print("   - Beautiful web interface")
    print("   - Movie recommendations")
    print("   - Admin panel for managing movies")
    print("   - URL: http://localhost:5000")
    print()
    print("2. 📓 Jupyter Notebook")
    print("   - Interactive notebook")
    print("   - Step-by-step learning")
    print("   - Data analysis and visualizations")
    print()
    print("3. 💻 Command Line Interface")
    print("   - Simple text-based interface")
    print("   - Movie recommendations")
    print("   - Interactive mode")
    print()
    print("4. 🔧 Movie Manager (CLI)")
    print("   - Add, edit, remove movies")
    print("   - Search and view movies")
    print("   - Database statistics")
    print()
    print("5. 🧪 Test Web Application")
    print("   - Test if web app is working")
    print("   - Check API endpoints")
    print()
    print("6. ❌ Exit")
    print()

def run_web_app():
    """Start the web application"""
    print("🚀 Starting Web Application...")
    print("📱 Open your browser and go to: http://localhost:5000")
    print("🎉 Enjoy your Movie Recommendation System!")
    print("\nPress Ctrl+C to stop the server")
    print("-" * 50)
    
    try:
        subprocess.run([sys.executable, "app.py"])
    except KeyboardInterrupt:
        print("\n👋 Web server stopped. Thanks for using the Movie Recommendation System!")

def run_jupyter():
    """Start Jupyter Notebook"""
    print("📓 Starting Jupyter Notebook...")
    print("📱 Your browser should open automatically")
    print("📝 Open 'Movie_Recommendation_System.ipynb' to get started")
    print("\nPress Ctrl+C to stop Jupyter")
    print("-" * 50)
    
    try:
        subprocess.run([sys.executable, "-m", "jupyter", "notebook"])
    except KeyboardInterrupt:
        print("\n👋 Jupyter stopped. Thanks for using the Movie Recommendation System!")

def run_cli():
    """Start the command line interface"""
    print("💻 Starting Command Line Interface...")
    print("-" * 50)
    
    try:
        subprocess.run([sys.executable, "run_recommendation_system.py"])
    except KeyboardInterrupt:
        print("\n👋 CLI stopped. Thanks for using the Movie Recommendation System!")

def run_movie_manager():
    """Start the movie manager"""
    print("🔧 Starting Movie Manager...")
    print("-" * 50)
    
    try:
        subprocess.run([sys.executable, "movie_manager.py"])
    except KeyboardInterrupt:
        print("\n👋 Movie Manager stopped. Thanks for using the Movie Recommendation System!")

def test_web_app():
    """Test the web application"""
    print("🧪 Testing Web Application...")
    print("-" * 50)
    
    try:
        subprocess.run([sys.executable, "test_web_app.py"])
    except KeyboardInterrupt:
        print("\n👋 Test stopped.")

def main():
    """Main function"""
    print_banner()
    
    while True:
        show_menu()
        
        try:
            choice = input("Enter your choice (1-6): ").strip()
            
            if choice == '1':
                run_web_app()
            elif choice == '2':
                run_jupyter()
            elif choice == '3':
                run_cli()
            elif choice == '4':
                run_movie_manager()
            elif choice == '5':
                test_web_app()
            elif choice == '6':
                print("👋 Goodbye! Thanks for using the Movie Recommendation System!")
                break
            else:
                print("❌ Invalid choice! Please enter 1-6.")
                input("Press Enter to continue...")
                print("\n" + "="*60 + "\n")
        except KeyboardInterrupt:
            print("\n👋 Goodbye! Thanks for using the Movie Recommendation System!")
            break
        except Exception as e:
            print(f"❌ Error: {e}")
            input("Press Enter to continue...")
            print("\n" + "="*60 + "\n")

if __name__ == "__main__":
    main()




