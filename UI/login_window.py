import tkinter as tk
from tkinter import ttk, messagebox
import tkinter.font as tkFont
from HOSPITAL_CORE import Hospital, DatabaseManager

class LoginWindow:
    """Modern Login Window with Role-based Access"""
    
    def __init__(self, root, hospital):
        self.root = root
        self.hospital = hospital
        self.db_manager = DatabaseManager()
        self.setup_ui()
    
    def setup_ui(self):
        """Setup the login interface"""
        self.root.title("Hospital Management System - Login")
        self.root.geometry("1000x700")
        self.root.configure(bg='#2c3e50')
        
        # Center the window
        self.root.eval('tk::PlaceWindow . center')
        
        # Create main frame
        main_frame = tk.Frame(self.root, bg='#2c3e50')
        main_frame.pack(expand=True, fill='both', padx=50, pady=50)
        
        # Title
        title_font = tkFont.Font(family="Helvetica", size=28, weight="bold")
        title_label = tk.Label(
            main_frame, 
            text="🏥 Advanced Hospital Management", 
            font=title_font,
            fg='#ecf0f1',
            bg='#2c3e50'
        )
        title_label.pack(pady=(0, 40))
        
        # Login container
        login_container = tk.Frame(main_frame, bg='#34495e', relief='raised', bd=2)
        login_container.pack(expand=True, fill='both')
        
        # Left side - Welcome message
        left_frame = tk.Frame(login_container, bg='#34495e')
        left_frame.pack(side='left', expand=True, fill='both', padx=20, pady=40)
        
        welcome_font = tkFont.Font(family="Helvetica", size=18, weight="bold")
        welcome_label = tk.Label(
            left_frame,
            text="Welcome Back!",
            font=welcome_font,
            fg='#ecf0f1',
            bg='#34495e'
        )
        welcome_label.pack(pady=(20, 10))
        
        features = [
            "• Patient Registration & Management",
            "• Doctor Scheduling & Appointments",
            "• Medical Records & Billing",
            "• Real-time Dashboard Analytics",
            "• Multi-role Access Control"
        ]
        
        for feature in features:
            feature_label = tk.Label(
                left_frame,
                text=feature,
                font=("Helvetica", 12),
                fg='#bdc3c7',
                bg='#34495e',
                anchor='w'
            )
            feature_label.pack(fill='x', pady=5)
        
        # Right side - Login form
        right_frame = tk.Frame(login_container, bg='#34495e')
        right_frame.pack(side='right', expand=True, fill='both', padx=40, pady=40)
        
        form_title = tk.Label(
            right_frame,
            text="Login to System",
            font=("Helvetica", 20, "bold"),
            fg='#ecf0f1',
            bg='#34495e'
        )
        form_title.pack(pady=(0, 30))
        
        # Role selection
        role_label = tk.Label(
            right_frame,
            text="Select Role:",
            font=("Helvetica", 12, "bold"),
            fg='#ecf0f1',
            bg='#34495e',
            anchor='w'
        )
        role_label.pack(fill='x', pady=(0, 5))
        
        self.role_var = tk.StringVar(value="Admin")
        roles = ["Admin", "Doctor", "Receptionist", "Nurse"]
        
        role_frame = tk.Frame(right_frame, bg='#34495e')
        role_frame.pack(fill='x', pady=(0, 20))
        
        for i, role in enumerate(roles):
            rb = tk.Radiobutton(
                role_frame,
                text=role,
                variable=self.role_var,
                value=role,
                font=("Helvetica", 11),
                fg='#ecf0f1',
                bg='#34495e',
                selectcolor='#2c3e50',
                activebackground='#34495e',
                activeforeground='#3498db'
            )
            rb.pack(side='left', padx=(0, 20))
        
        # Username
        username_label = tk.Label(
            right_frame,
            text="Username:",
            font=("Helvetica", 12, "bold"),
            fg='#ecf0f1',
            bg='#34495e',
            anchor='w'
        )
        username_label.pack(fill='x', pady=(10, 5))
        
        self.username_entry = tk.Entry(
            right_frame,
            font=("Helvetica", 12),
            bg='#ecf0f1',
            fg='#2c3e50',
            insertbackground='#2c3e50',
            relief='solid',
            bd=1
        )
        self.username_entry.pack(fill='x', pady=(0, 15))
        self.username_entry.insert(0, "admin")  # Default username
        
        # Password
        password_label = tk.Label(
            right_frame,
            text="Password:",
            font=("Helvetica", 12, "bold"),
            fg='#ecf0f1',
            bg='#34495e',
            anchor='w'
        )
        password_label.pack(fill='x', pady=(5, 5))
        
        self.password_entry = tk.Entry(
            right_frame,
            show="*",
            font=("Helvetica", 12),
            bg='#ecf0f1',
            fg='#2c3e50',
            insertbackground='#2c3e50',
            relief='solid',
            bd=1
        )
        self.password_entry.pack(fill='x', pady=(0, 30))
        self.password_entry.insert(0, "admin123")  # Default password
        
        # Login button
        login_btn = tk.Button(
            right_frame,
            text="LOGIN",
            command=self.authenticate,
            font=("Helvetica", 14, "bold"),
            bg='#3498db',
            fg='white',
            activebackground='#2980b9',
            activeforeground='white',
            relief='raised',
            bd=0,
            padx=30,
            pady=10
        )
        login_btn.pack(pady=(10, 10))
        
        # Bind Enter key to login
        self.root.bind('<Return>', lambda event: self.authenticate())
        
        # Focus on username field
        self.username_entry.focus()
        
        # Ensure window is visible
        self.show_window()
    
    def show_window(self):
        """Ensure window is visible and focused"""
        self.root.deiconify()
        self.root.attributes('-topmost', True)
        self.root.after(100, lambda: self.root.attributes('-topmost', False))
        self.root.focus_force()
    
    def authenticate(self):
        """Authenticate user credentials"""
        username = self.username_entry.get().strip()
        password = self.password_entry.get().strip()
        role = self.role_var.get()
        
        if not username or not password:
            messagebox.showerror("Error", "Please enter both username and password")
            return
        
        # Simple authentication (in real system, use proper authentication)
        if username == "admin" and password == "admin123":
            self.open_dashboard(role)
        elif username == "doctor" and password == "doctor123":
            self.open_dashboard("Doctor")
        elif username == "reception" and password == "reception123":
            self.open_dashboard("Receptionist")
        elif username == "nurse" and password == "nurse123":
            self.open_dashboard("Nurse")
        else:
            messagebox.showerror("Error", "Invalid credentials! Try:\nAdmin: admin/admin123\nDoctor: doctor/doctor123\nReception: reception/reception123\nNurse: nurse/nurse123")
    
    def open_dashboard(self, role):
        """Open the main dashboard based on role"""
        from .main_dashboard import MainDashboard
        
        # Close login window
        self.root.withdraw()
        
        # Create dashboard window
        dashboard_window = tk.Toplevel(self.root)
        dashboard_app = MainDashboard(dashboard_window, self.hospital, role, self.root)
        
        # Center and show dashboard
        dashboard_window.geometry("1400x900")
        dashboard_window.title(f"Hospital Management - {role} Dashboard")
        
        # Ensure dashboard is visible and focused
        dashboard_window.deiconify()
        dashboard_window.focus_force()
        
        # Handle window close
        dashboard_window.protocol("WM_DELETE_WINDOW", self.logout_from_dashboard)
    
    def logout_from_dashboard(self):
        """Handle dashboard window close"""
        self.root.destroy()