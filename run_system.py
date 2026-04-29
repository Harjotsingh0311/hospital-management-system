#!/usr/bin/env python3
"""
Fixed version to ensure GUI displays properly
"""

import os
import sys
import tkinter as tk

def main():
    print("🏥 Starting Hospital Management System...")
    print("🔧 This will automatically create:")
    print("   - data/ folder")
    print("   - hospital_data.db database")
    print("   - All tables and sample data")
    print("   - Modern UI application")
    print("\n" + "="*50)
    
    try:
        # Add current directory to path
        current_dir = os.path.dirname(os.path.abspath(__file__))
        sys.path.append(current_dir)
        
        from HOSPITAL_CORE import Hospital
        from UI.login_window import LoginWindow
        
        # Create hospital instance - this initializes everything
        print("🔄 Initializing hospital system...")
        hospital = Hospital()
        
        # Create and start the application
        print("🖥️  Starting GUI application...")
        root = tk.Tk()
        
        # Set window properties
        root.title("Hospital Management System")
        root.geometry("1000x700")
        
        # Create login window
        login_app = LoginWindow(root, hospital)
        
        print("✅ System initialized successfully!")
        print("🎮 GUI application started!")
        print("🔑 Login with: admin / admin123")
        print("📍 If window doesn't appear, check your taskbar!")
        
        # Start the main loop
        root.mainloop()
        
    except Exception as e:
        print(f"❌ Error: {e}")
        import traceback
        traceback.print_exc()
        print("\n🔧 Troubleshooting steps:")
        print("1. Make sure all files are in correct folders")
        print("2. Check Python version (3.6+)")
        print("3. Ensure tkinter is installed")
        input("\nPress Enter to exit...")

if __name__ == "__main__":
    main()