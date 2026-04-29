#!/usr/bin/env python3
"""
Advanced Hospital Management System
OOPS Lab Project - University Level Competition
"""

import tkinter as tk
from HOSPITAL_CORE import Hospital
from UI.login_window import LoginWindow

def main():
    """Main application entry point"""
    print("🚀 Starting Advanced Hospital Management System...")
    print("🏥 Developed for University OOPS Lab Competition")
    print("📊 Features: 17+ Classes, OOP Principles, Database, Modern UI")
    print("=" * 60)
    
    # Create hospital instance (Singleton)
    hospital = Hospital()
    
    # Create main application window
    root = tk.Tk()
    
    # Set application icon and title
    root.title("Advanced Hospital Management System")
    
    # Create and start login window
    login_app = LoginWindow(root, hospital)
    
    # Start the application
    root.mainloop()

if __name__ == "__main__":
    main()