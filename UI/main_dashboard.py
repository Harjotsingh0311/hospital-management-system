import tkinter as tk
from tkinter import ttk, messagebox
import tkinter.font as tkFont
from HOSPITAL_CORE import Hospital, DatabaseManager

class MainDashboard:
    """Main Dashboard with Role-based Features"""
    
    def __init__(self, root, hospital, role, login_window):
        self.root = root
        self.hospital = hospital
        self.role = role
        self.login_window = login_window
        self.db_manager = DatabaseManager()
        self.setup_ui()
    
    def setup_ui(self):
        """Setup the main dashboard interface"""
        self.root.title(f"Hospital Management System - {self.role} Dashboard")
        self.root.geometry("1400x900")
        self.root.configure(bg='#ecf0f1')
        
        # Create main container
        main_container = tk.Frame(self.root, bg='#ecf0f1')
        main_container.pack(fill='both', expand=True)
        
        # Header
        self.create_header(main_container)
        
        # Content area
        self.create_content_area(main_container)
        
        # Show default dashboard
        self.show_dashboard()
    
    def create_header(self, parent):
        """Create dashboard header"""
        header = tk.Frame(parent, bg='#2c3e50', height=80)
        header.pack(fill='x', side='top')
        header.pack_propagate(False)
        
        # Title
        title_font = tkFont.Font(family="Helvetica", size=20, weight="bold")
        title_label = tk.Label(
            header,
            text=f"🏥 Hospital Management - {self.role} Panel",
            font=title_font,
            fg='#ecf0f1',
            bg='#2c3e50'
        )
        title_label.pack(side='left', padx=20, pady=20)
        
        # User info and logout
        user_frame = tk.Frame(header, bg='#2c3e50')
        user_frame.pack(side='right', padx=20, pady=20)
        
        user_label = tk.Label(
            user_frame,
            text=f"Welcome, {self.role}",
            font=("Helvetica", 12, "bold"),
            fg='#ecf0f1',
            bg='#2c3e50'
        )
        user_label.pack(side='left', padx=(0, 20))
        
        logout_btn = tk.Button(
            user_frame,
            text="Logout",
            command=self.logout,
            font=("Helvetica", 10, "bold"),
            bg='#e74c3c',
            fg='white',
            activebackground='#c0392b',
            relief='raised',
            bd=0,
            padx=15,
            pady=5
        )
        logout_btn.pack(side='right')
    
    def create_content_area(self, parent):
        """Create main content area with navigation and workspace"""
        content_frame = tk.Frame(parent, bg='#bdc3c7')
        content_frame.pack(fill='both', expand=True)
        
        # Navigation sidebar
        self.create_sidebar(content_frame)
        
        # Workspace
        self.workspace = tk.Frame(content_frame, bg='#ecf0f1')
        self.workspace.pack(side='right', fill='both', expand=True)
    
    def create_sidebar(self, parent):
        """Create navigation sidebar based on role"""
        sidebar = tk.Frame(parent, bg='#34495e', width=250)
        sidebar.pack(side='left', fill='y')
        sidebar.pack_propagate(False)
        
        # Navigation title
        nav_title = tk.Label(
            sidebar,
            text="Navigation",
            font=("Helvetica", 16, "bold"),
            fg='#ecf0f1',
            bg='#34495e',
            pady=20
        )
        nav_title.pack(fill='x')
        
        # Navigation buttons based on role
        nav_buttons = self.get_navigation_buttons()
        
        self.nav_var = tk.StringVar()
        
        for btn_text, btn_command in nav_buttons:
            nav_btn = tk.Radiobutton(
                sidebar,
                text=btn_text,
                variable=self.nav_var,
                value=btn_text,
                command=btn_command,
                font=("Helvetica", 12),
                fg='#ecf0f1',
                bg='#34495e',
                selectcolor='#2c3e50',
                activebackground='#3498db',
                activeforeground='white',
                indicatoron=0,
                width=20,
                pady=10
            )
            nav_btn.pack(pady=5, padx=10)
    
    def get_navigation_buttons(self):
        """Get navigation buttons based on user role"""
        common_buttons = [
            ("📊 Dashboard", self.show_dashboard),
            ("👤 Profile", self.show_profile)
        ]
        
        role_buttons = {
            "Admin": [
                ("🏥 Hospital Stats", self.show_hospital_stats),
                ("👥 Manage Staff", self.show_staff_management),
                ("📋 All Patients", self.show_patient_management),
                ("💰 Billing System", self.show_billing_management),
                ("📈 Reports", self.show_reports)
            ],
            "Doctor": [
                ("📅 My Appointments", self.show_doctor_appointments),  # CHANGED
                ("👥 My Patients", self.show_doctor_patients),
                ("📝 Medical Records", self.show_medical_records),
                ("💊 Prescriptions", self.show_prescriptions)
            ],
            "Receptionist": [
                ("➕ Register Patient", self.show_patient_registration),
                ("📅 Manage Appointments", self.show_appointment_management),  # CHANGED
                ("👥 Patient Directory", self.show_patient_directory),
                ("💰 Create Bill", self.show_billing_creation)
            ],
            "Nurse": [
                ("👥 Patient Care", self.show_nurse_patients),
                ("💊 Medication", self.show_medication_management),
                ("📊 Vital Signs", self.show_vital_signs),
                ("🏥 Ward Management", self.show_ward_management)
            ]
        }
        
        return common_buttons + role_buttons.get(self.role, [])
        
        role_buttons = {
            "Admin": [
                ("🏥 Hospital Stats", self.show_hospital_stats),
                ("👥 Manage Staff", self.show_staff_management),
                ("📋 All Patients", self.show_patient_management),
                ("💰 Billing System", self.show_billing_management),
                ("📈 Reports", self.show_reports)
            ],
            "Doctor": [
                ("📅 My Appointments", self.show_doctor_appointments),
                ("👥 My Patients", self.show_doctor_patients),
                ("📝 Medical Records", self.show_medical_records),
                ("💊 Prescriptions", self.show_prescriptions)
            ],
            "Receptionist": [
                ("➕ Register Patient", self.show_patient_registration),
                ("📅 Manage Appointments", self.show_appointment_management),
                ("👥 Patient Directory", self.show_patient_directory),
                ("💰 Create Bill", self.show_billing_creation)
            ],
            "Nurse": [
                ("👥 Patient Care", self.show_nurse_patients),
                ("💊 Medication", self.show_medication_management),
                ("📊 Vital Signs", self.show_vital_signs),
                ("🏥 Ward Management", self.show_ward_management)
            ]
        }
        
        return common_buttons + role_buttons.get(self.role, [])
    
    def show_dashboard(self):
        """Show dashboard view"""
        self.clear_workspace()
        
        # Title
        title = tk.Label(
            self.workspace,
            text="📊 System Dashboard",
            font=("Helvetica", 24, "bold"),
            fg='#2c3e50',
            bg='#ecf0f1',
            pady=20
        )
        title.pack()
        
        # Stats container
        stats_container = tk.Frame(self.workspace, bg='#ecf0f1')
        stats_container.pack(fill='both', expand=True, padx=20, pady=10)
        
        # Load data for stats
        try:
            patients = self.db_manager.load_all_patients()
            staff = self.db_manager.load_all_staff()
            appointments = self.db_manager.load_all_appointments()
            bills = self.db_manager.load_all_bills()
            
            stats_data = [
                ("Total Patients", len(patients), "#3498db"),
                ("Active Staff", len(staff), "#2ecc71"),
                ("Today's Appointments", len([a for a in appointments]), "#e74c3c"),
                ("Pending Bills", len([b for b in bills if b['status'] != 'Paid']), "#f39c12"),
                ("OPD Patients", len([p for p in patients if p['patient_type'] == 'OPD']), "#9b59b6"),
                ("IPD Patients", len([p for p in patients if p['patient_type'] == 'IPD']), "#1abc9c")
            ]
            
            # Create stats grid
            stats_frame = tk.Frame(stats_container, bg='#ecf0f1')
            stats_frame.pack(pady=20)
            
            for i, (stat_name, stat_value, color) in enumerate(stats_data):
                row = i // 3
                col = i % 3
                
                stat_frame = tk.Frame(stats_frame, bg=color, relief='raised', bd=2)
                stat_frame.grid(row=row, column=col, padx=10, pady=10, sticky='nsew')
                
                stat_value_label = tk.Label(
                    stat_frame,
                    text=str(stat_value),
                    font=("Helvetica", 32, "bold"),
                    fg='white',
                    bg=color
                )
                stat_value_label.pack(pady=(20, 5))
                
                stat_name_label = tk.Label(
                    stat_frame,
                    text=stat_name,
                    font=("Helvetica", 14),
                    fg='white',
                    bg=color
                )
                stat_name_label.pack(pady=(5, 20))
            
            # Configure grid weights
            for i in range(3):
                stats_frame.columnconfigure(i, weight=1)
            for i in range(2):
                stats_frame.rowconfigure(i, weight=1)
                
        except Exception as e:
            error_label = tk.Label(
                self.workspace,
                text=f"Error loading dashboard data: {str(e)}",
                font=("Helvetica", 12),
                fg='red',
                bg='#ecf0f1'
            )
            error_label.pack(pady=20)
    
    def show_patient_management(self):
        """Show patient management interface"""
        self.clear_workspace()
        
        try:
            from .patient_management import PatientManagement
            PatientManagement(self.workspace, self.hospital, self.role)
        except ImportError as e:
            error_label = tk.Label(
                self.workspace,
                text=f"Patient Management module not available: {str(e)}",
                font=("Helvetica", 12),
                fg='red',
                bg='#ecf0f1'
            )
            error_label.pack(pady=20)
    
    def show_staff_management(self):
        """Show staff management interface"""
        self.clear_workspace()
        
        try:
            from .doctor_management import DoctorManagement
            DoctorManagement(self.workspace, self.hospital, self.role)
        except ImportError as e:
            error_label = tk.Label(
                self.workspace,
                text=f"Staff Management module not available: {str(e)}",
                font=("Helvetica", 12),
                fg='red',
                bg='#ecf0f1'
            )
            error_label.pack(pady=20)
    
    def show_billing_management(self):
        """Show billing management interface"""
        self.clear_workspace()
        
        try:
            from .billing_management import BillingManagement
            BillingManagement(self.workspace, self.hospital, self.role)
        except ImportError as e:
            error_label = tk.Label(
                self.workspace,
                text=f"Billing Management module not available: {str(e)}",
                font=("Helvetica", 12),
                fg='red',
                bg='#ecf0f1'
            )
            error_label.pack(pady=20)
    
    def clear_workspace(self):
        """Clear the workspace"""
        for widget in self.workspace.winfo_children():
            widget.destroy()
    
    # Placeholder methods for other navigation items
    def show_profile(self):
        self.clear_workspace()
        label = tk.Label(self.workspace, text="Profile Management - Coming Soon", 
                        font=("Helvetica", 16), bg='#ecf0f1')
        label.pack(pady=50)
    
    def show_hospital_stats(self):
        self.clear_workspace()
        label = tk.Label(self.workspace, text="Hospital Statistics - Coming Soon", 
                        font=("Helvetica", 16), bg='#ecf0f1')
        label.pack(pady=50)
    
    def show_reports(self):
        self.clear_workspace()
        label = tk.Label(self.workspace, text="Reports - Coming Soon", 
                        font=("Helvetica", 16), bg='#ecf0f1')
        label.pack(pady=50)
    
    def show_doctor_appointments(self):
        self.clear_workspace()
        label = tk.Label(self.workspace, text="Doctor Appointments - Coming Soon", 
                        font=("Helvetica", 16), bg='#ecf0f1')
        label.pack(pady=50)
    
    def show_doctor_patients(self):
        self.clear_workspace()
        label = tk.Label(self.workspace, text="My Patients - Coming Soon", 
                        font=("Helvetica", 16), bg='#ecf0f1')
        label.pack(pady=50)
    
    def show_medical_records(self):
        self.clear_workspace()
        label = tk.Label(self.workspace, text="Medical Records - Coming Soon", 
                        font=("Helvetica", 16), bg='#ecf0f1')
        label.pack(pady=50)
    
    def show_prescriptions(self):
        self.clear_workspace()
        label = tk.Label(self.workspace, text="Prescriptions - Coming Soon", 
                        font=("Helvetica", 16), bg='#ecf0f1')
        label.pack(pady=50)
    
    def show_patient_registration(self):
        """Show patient registration interface"""
        self.clear_workspace()
        
        try:
            from .patient_management import PatientManagement
            PatientManagement(self.workspace, self.hospital, self.role)
        except ImportError as e:
            error_label = tk.Label(
                self.workspace,
                text=f"Patient Management module not available: {str(e)}",
                font=("Helvetica", 12),
                fg='red',
                bg='#ecf0f1'
            )
            error_label.pack(pady=20)

    def show_patient_directory(self):
        """Show patient directory"""
        self.clear_workspace()
        
        try:
            from .patient_management import PatientManagement
            PatientManagement(self.workspace, self.hospital, self.role)
        except ImportError as e:
            error_label = tk.Label(
                self.workspace,
                text=f"Patient Management module not available: {str(e)}",
                font=("Helvetica", 12),
                fg='red',
                bg='#ecf0f1'
            )
            error_label.pack(pady=20)
    
    def show_appointment_management(self):
        """Show appointment management interface"""
        self.clear_workspace()
        
        try:
            from .appointment_management import AppointmentManagement
            AppointmentManagement(self.workspace, self.hospital, self.role)
        except ImportError as e:
            error_label = tk.Label(
                self.workspace,
                text=f"Appointment Management module not available: {str(e)}",
                font=("Helvetica", 12),
                fg='red',
                bg='#ecf0f1'
            )
            error_label.pack(pady=20)

    def show_doctor_appointments(self):
        """Show doctor's appointment management"""
        self.clear_workspace()
        
        try:
            from .appointment_management import AppointmentManagement
            AppointmentManagement(self.workspace, self.hospital, self.role)
        except ImportError as e:
            error_label = tk.Label(
                self.workspace,
                text=f"Appointment Management module not available: {str(e)}",
                font=("Helvetica", 12),
                fg='red',
                bg='#ecf0f1'
            )
            error_label.pack(pady=20)
    
    def show_patient_directory(self):
        self.clear_workspace()
        label = tk.Label(self.workspace, text="Patient Directory - Coming Soon", 
                        font=("Helvetica", 16), bg='#ecf0f1')
        label.pack(pady=50)
    
    def show_billing_creation(self):
        self.clear_workspace()
        label = tk.Label(self.workspace, text="Billing Creation - Coming Soon", 
                        font=("Helvetica", 16), bg='#ecf0f1')
        label.pack(pady=50)
    
    def show_nurse_patients(self):
        self.clear_workspace()
        label = tk.Label(self.workspace, text="Patient Care - Coming Soon", 
                        font=("Helvetica", 16), bg='#ecf0f1')
        label.pack(pady=50)
    
    def show_medication_management(self):
        self.clear_workspace()
        label = tk.Label(self.workspace, text="Medication Management - Coming Soon", 
                        font=("Helvetica", 16), bg='#ecf0f1')
        label.pack(pady=50)
    
    def show_vital_signs(self):
        self.clear_workspace()
        label = tk.Label(self.workspace, text="Vital Signs - Coming Soon", 
                        font=("Helvetica", 16), bg='#ecf0f1')
        label.pack(pady=50)
    
    def show_ward_management(self):
        self.clear_workspace()
        label = tk.Label(self.workspace, text="Ward Management - Coming Soon", 
                        font=("Helvetica", 16), bg='#ecf0f1')
        label.pack(pady=50)
    
    def logout(self):
        """Logout and return to login screen"""
        self.root.destroy()
        self.login_window.deiconify()