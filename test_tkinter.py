#!/usr/bin/env python3
"""
Test if tkinter is working
"""

try:
    import tkinter as tk
    from tkinter import messagebox
    
    # Test basic tkinter functionality
    root = tk.Tk()
    root.withdraw()  # Hide the main window
    
    messagebox.showinfo("Tkinter Test", "✅ Tkinter is working perfectly!")
    print("✅ Tkinter is installed and working")
    
except ImportError:
    print("❌ Tkinter is not installed")
    print("On Windows, tkinter should be included with Python")
except Exception as e:
    print(f"❌ Tkinter error: {e}")