#!/usr/bin/env python3
"""
Jarvis AI Assistant Launcher
Checks dependencies and starts the assistant
"""

import sys
import subprocess
import os

def check_python_version():
    """Check if Python version is compatible"""
    if sys.version_info < (3, 7):
        print("Error: Python 3.7 or higher is required")
        print(f"Current version: {sys.version}")
        return False
    return True

def install_dependencies():
    """Install required dependencies"""
    try:
        print("Installing dependencies...")
        subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])
        return True
    except subprocess.CalledProcessError as e:
        print(f"Error installing dependencies: {e}")
        return False

def check_microphone():
    """Check if microphone is available"""
    try:
        import speech_recognition as sr
        mic = sr.Microphone()
        print("Microphone check: OK")
        return True
    except Exception as e:
        print(f"Microphone check failed: {e}")
        print("Please ensure microphone is connected and working")
        return False

def main():
    """Main launcher function"""
    print("=" * 50)
    print("Jarvis AI Assistant Launcher")
    print("=" * 50)
    
    # Check Python version
    if not check_python_version():
        input("Press Enter to exit...")
        return
    
    # Install dependencies
    if not install_dependencies():
        input("Press Enter to exit...")
        return
    
    # Check microphone
    if not check_microphone():
        print("Warning: Microphone issues detected. Voice features may not work.")
        response = input("Continue anyway? (y/n): ")
        if response.lower() != 'y':
            return
    
    print("\nStarting Jarvis AI Assistant...")
    print("=" * 50)
    
    # Start the main application
    try:
        from main import JarvisAI
        jarvis = JarvisAI()
        jarvis.run()
    except KeyboardInterrupt:
        print("\nJarvis stopped by user")
    except Exception as e:
        print(f"Error starting Jarvis: {e}")
        input("Press Enter to exit...")

if __name__ == "__main__":
    main() 