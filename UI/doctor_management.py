import tkinter as tk
from tkinter import ttk, messagebox
import tkinter.font as tkFont
from HOSPITAL_CORE import Department, Specialization, Doctor, Nurse, Receptionist, Admin
from UTILS import Validators

class DoctorManagement:
    """Doctor and Staff Management Interface"""
    
    def __init__(self, parent, hospital, role):
        self.parent = parent
        self.hospital = hospital
        self.role = role
        self.setup_ui()
    
    def setup_ui(self):
        """Setup doctor management interface"""
        # Main container
        main_frame = tk.Frame(self.parent, bg='#ecf0f1')
        main_frame.pack(fill='both', expand=True, padx=20, pady=20)
        
        # Title
        title = tk.Label(
            main_frame,
            text="👨‍⚕️ Staff Management",
            font=("Helvetica", 24, "bold"),
            fg='#2c3e50',
            bg='#ecf0f1'
        )
        title.pack(pady=(0, 20))
        
        # Create notebook for tabs
        notebook = ttk.Notebook(main_frame)
        notebook.pack(fill='both', expand=True)
        
        # Add Staff Tab
        add_frame = tk.Frame(notebook, bg='#ecf0f1')
        notebook.add(add_frame, text='➕ Add Staff')
        
        # View Staff Tab
        view_frame = tk.Frame(notebook, bg='#ecf0f1')
        notebook.add(view_frame, text='📋 View Staff')
        
        # Doctor Schedule Tab
        schedule_frame = tk.Frame(notebook, bg='#ecf0f1')
        notebook.add(schedule_frame, text='📅 Doctor Schedule')
        
        self.setup_add_staff_tab(add_frame)
        self.setup_view_staff_tab(view_frame)
        self.setup_schedule_tab(schedule_frame)
    
    def setup_add_staff_tab(self, parent):
        """Setup staff registration form"""
        form_frame = tk.Frame(parent, bg='white', relief='solid', bd=1)
        form_frame.pack(fill='both', expand=True, padx=20, pady=20)
        
        # Staff Type Selection
        type_frame = tk.Frame(form_frame, bg='white')
        type_frame.pack(fill='x', padx=20, pady=10)
        
        type_label = tk.Label(
            type_frame,
            text="Staff Type:",
            font=("Helvetica", 12, "bold"),
            fg='#2c3e50',
            bg='white'
        )
        type_label.pack(side='left')
        
        self.staff_type = tk.StringVar(value="Doctor")
        
        types = [("Doctor", "Doctor"), 
                ("Nurse", "Nurse"), 
                ("Receptionist", "Receptionist"),
                ("Admin", "Admin")]
        
        for text, value in types:
            rb = tk.Radiobutton(
                type_frame,
                text=text,
                variable=self.staff_type,
                value=value,
                font=("Helvetica", 11),
                fg='#2c3e50',
                bg='white',
                command=self.on_staff_type_change
            )
            rb.pack(side='left', padx=20)
        
        # Form fields
        fields_frame = tk.Frame(form_frame, bg='white')
        fields_frame.pack(fill='both', expand=True, padx=20, pady=10)
        
        # Name
        name_frame = tk.Frame(fields_frame, bg='white')
        name_frame.pack(fill='x', pady=5)
        
        tk.Label(name_frame, text="Full Name:*", font=("Helvetica", 11), 
                bg='white', fg='#2c3e50').pack(side='left')
        self.name_entry = tk.Entry(name_frame, font=("Helvetica", 11), width=40)
        self.name_entry.pack(side='right', padx=10)
        
        # Age
        age_frame = tk.Frame(fields_frame, bg='white')
        age_frame.pack(fill='x', pady=5)
        
        tk.Label(age_frame, text="Age:*", font=("Helvetica", 11), 
                bg='white', fg='#2c3e50').pack(side='left')
        self.age_entry = tk.Entry(age_frame, font=("Helvetica", 11), width=40)
        self.age_entry.pack(side='right', padx=10)
        
        # Contact
        contact_frame = tk.Frame(fields_frame, bg='white')
        contact_frame.pack(fill='x', pady=5)
        
        tk.Label(contact_frame, text="Contact:*", font=("Helvetica", 11), 
                bg='white', fg='#2c3e50').pack(side='left')
        self.contact_entry = tk.Entry(contact_frame, font=("Helvetica", 11), width=40)
        self.contact_entry.pack(side='right', padx=10)
        
        # Address
        address_frame = tk.Frame(fields_frame, bg='white')
        address_frame.pack(fill='x', pady=5)
        
        tk.Label(address_frame, text="Address:*", font=("Helvetica", 11), 
                bg='white', fg='#2c3e50').pack(side='left')
        self.address_entry = tk.Entry(address_frame, font=("Helvetica", 11), width=40)
        self.address_entry.pack(side='right', padx=10)
        
        # Department (for Doctor, Nurse, Receptionist)
        dept_frame = tk.Frame(fields_frame, bg='white')
        dept_frame.pack(fill='x', pady=5)
        
        tk.Label(dept_frame, text="Department:*", font=("Helvetica", 11), 
                bg='white', fg='#2c3e50').pack(side='left')
        self.dept_combo = ttk.Combobox(dept_frame, 
                                     values=[dept.value for dept in Department], 
                                     font=("Helvetica", 11),
                                     width=37,
                                     state="readonly")
        self.dept_combo.pack(side='right', padx=10)
        self.dept_combo.set(Department.CARDIOLOGY.value)
        
        # Special Fields Frame
        self.special_frame = tk.Frame(fields_frame, bg='white')
        self.special_frame.pack(fill='x', pady=5)
        
        # Salary
        salary_frame = tk.Frame(fields_frame, bg='white')
        salary_frame.pack(fill='x', pady=5)
        
        tk.Label(salary_frame, text="Salary (₹):", font=("Helvetica", 11), 
                bg='white', fg='#2c3e50').pack(side='left')
        self.salary_entry = tk.Entry(salary_frame, font=("Helvetica", 11), width=40)
        self.salary_entry.pack(side='right', padx=10)
        self.salary_entry.insert(0, "50000")
        
        # Register Button
        button_frame = tk.Frame(form_frame, bg='white')
        button_frame.pack(fill='x', padx=20, pady=20)
        
        register_btn = tk.Button(
            button_frame,
            text="Add Staff Member",
            command=self.add_staff,
            font=("Helvetica", 12, "bold"),
            bg='#3498db',
            fg='white',
            padx=20,
            pady=10
        )
        register_btn.pack()
        
        # Set initial special fields
        self.on_staff_type_change()
    
    def on_staff_type_change(self):
        """Update form based on staff type selection"""
        # Clear special fields
        for widget in self.special_frame.winfo_children():
            widget.destroy()
        
        staff_type = self.staff_type.get()
        
        if staff_type == "Doctor":
            # Specialization
            tk.Label(self.special_frame, text="Specialization:*", font=("Helvetica", 11), 
                    bg='white', fg='#2c3e50').pack(side='left')
            self.spec_combo = ttk.Combobox(self.special_frame, 
                                         values=[spec.value for spec in Specialization], 
                                         font=("Helvetica", 11),
                                         width=37,
                                         state="readonly")
            self.spec_combo.pack(side='right', padx=10)
            self.spec_combo.set(Specialization.CARDIOLOGIST.value)
            
            # License Number
            license_frame = tk.Frame(self.special_frame, bg='white')
            license_frame.pack(fill='x', pady=5)
            
            tk.Label(license_frame, text="License No:*", font=("Helvetica", 11), 
                    bg='white', fg='#2c3e50').pack(side='left')
            self.license_entry = tk.Entry(license_frame, font=("Helvetica", 11), width=40)
            self.license_entry.pack(side='right', padx=10)
            self.license_entry.insert(0, "MC/1234/20")
            
        elif staff_type == "Nurse":
            # License Number for Nurse
            tk.Label(self.special_frame, text="Nurse License No:*", font=("Helvetica", 11), 
                    bg='white', fg='#2c3e50').pack(side='left')
            self.nurse_license_entry = tk.Entry(self.special_frame, font=("Helvetica", 11), width=40)
            self.nurse_license_entry.pack(side='right', padx=10)
            self.nurse_license_entry.insert(0, "NR/1001/20")
    
    def setup_view_staff_tab(self, parent):
        """Setup staff viewing interface"""
        # Filter frame
        filter_frame = tk.Frame(parent, bg='#ecf0f1')
        filter_frame.pack(fill='x', padx=20, pady=10)
        
        tk.Label(filter_frame, text="Filter by Role:", font=("Helvetica", 11), 
                bg='#ecf0f1').pack(side='left', padx=5)
        
        self.filter_role = tk.StringVar(value="All")
        roles = ["All", "Doctor", "Nurse", "Receptionist", "Admin"]
        
        for role in roles:
            rb = tk.Radiobutton(
                filter_frame,
                text=role,
                variable=self.filter_role,
                value=role,
                font=("Helvetica", 10),
                bg='#ecf0f1',
                command=self.load_staff
            )
            rb.pack(side='left', padx=10)
        
        # Staff list
        list_frame = tk.Frame(parent, bg='white', relief='solid', bd=1)
        list_frame.pack(fill='both', expand=True, padx=20, pady=10)
        
        # Treeview for staff list
        columns = ('ID', 'Name', 'Role', 'Department', 'Specialization', 'Contact', 'Status')
        self.staff_tree = ttk.Treeview(list_frame, columns=columns, show='headings', height=15)
        
        # Define headings
        for col in columns:
            self.staff_tree.heading(col, text=col)
            self.staff_tree.column(col, width=120)
        
        # Scrollbar
        scrollbar = ttk.Scrollbar(list_frame, orient=tk.VERTICAL, command=self.staff_tree.yview)
        self.staff_tree.configure(yscrollcommand=scrollbar.set)
        
        self.staff_tree.pack(side='left', fill='both', expand=True)
        scrollbar.pack(side='right', fill='y')
        
        # Load staff
        self.load_staff()
    
    def setup_schedule_tab(self, parent):
        """Setup doctor schedule interface"""
        schedule_frame = tk.Frame(parent, bg='white', relief='solid', bd=1)
        schedule_frame.pack(fill='both', expand=True, padx=20, pady=20)
        
        # Title
        title = tk.Label(
            schedule_frame,
            text="Doctor Appointment Schedule",
            font=("Helvetica", 18, "bold"),
            fg='#2c3e50',
            bg='white'
        )
        title.pack(pady=10)
        
        # Doctor selection
        doctor_frame = tk.Frame(schedule_frame, bg='white')
        doctor_frame.pack(fill='x', padx=20, pady=10)
        
        tk.Label(doctor_frame, text="Select Doctor:", font=("Helvetica", 12), 
                bg='white').pack(side='left')
        
        self.doctor_var = tk.StringVar()
        doctors = [f"{doc.name} ({doc.specialization.value})" for doc in self.hospital.doctors]
        doctor_combo = ttk.Combobox(doctor_frame, textvariable=self.doctor_var,
                                   values=doctors, font=("Helvetica", 11), width=40,
                                   state="readonly")
        doctor_combo.pack(side='left', padx=10)
        if doctors:
            doctor_combo.set(doctors[0])
        
        view_btn = tk.Button(
            doctor_frame,
            text="View Schedule",
            command=self.view_doctor_schedule,
            font=("Helvetica", 11, "bold"),
            bg='#3498db',
            fg='white'
        )
        view_btn.pack(side='left', padx=10)
        
        # Schedule display
        self.schedule_text = tk.Text(schedule_frame, height=20, font=("Helvetica", 11),
                                   bg='#f8f9fa', fg='#2c3e50')
        self.schedule_text.pack(fill='both', expand=True, padx=20, pady=10)
        
        # Load initial schedule
        if doctors:
            self.view_doctor_schedule()
    
    def add_staff(self):
        """Add a new staff member"""
        # Get form data
        name = self.name_entry.get().strip()
        age = self.age_entry.get().strip()
        contact = self.contact_entry.get().strip()
        address = self.address_entry.get().strip()
        salary = self.salary_entry.get().strip()
        staff_type = self.staff_type.get()
        department = self.dept_combo.get()
        
        # Validation
        if not all([name, age, contact, address, salary]):
            messagebox.showerror("Error", "Please fill all required fields")
            return
        
        if not Validators.validate_name(name):
            messagebox.showerror("Error", "Invalid name format")
            return
        
        if not Validators.validate_age(age):
            messagebox.showerror("Error", "Age must be between 0 and 150")
            return
        
        if not Validators.validate_contact(contact):
            messagebox.showerror("Error", "Invalid contact number (10 digits required)")
            return
        
        try:
            age_int = int(age)
            salary_float = float(salary)
            
            # Create staff based on type
            if staff_type == "Doctor":
                specialization = self.spec_combo.get()
                license_no = self.license_entry.get().strip()
                
                if not all([specialization, license_no]):
                    messagebox.showerror("Error", "Please fill all doctor-specific fields")
                    return
                
                staff_member = Doctor(
                    name, age_int, contact, address,
                    Department(department),
                    Specialization(specialization),
                    license_no
                )
                
            elif staff_type == "Nurse":
                license_no = self.nurse_license_entry.get().strip()
                if not license_no:
                    messagebox.showerror("Error", "License number required for nurses")
                    return
                
                staff_member = Nurse(
                    name, age_int, contact, address,
                    Department(department),
                    license_no
                )
                
            elif staff_type == "Receptionist":
                staff_member = Receptionist(
                    name, age_int, contact, address,
                    Department(department)
                )
                
            else:  # Admin
                staff_member = Admin(name, age_int, contact, address)
            
            staff_member.salary = salary_float
            
            # Add to hospital
            if self.hospital.add_staff(staff_member):
                messagebox.showinfo("Success", 
                                  f"Staff member added successfully!\n"
                                  f"Staff ID: {staff_member.staff_id}\n"
                                  f"Role: {staff_member.get_role()}")
                self.clear_form()
                self.load_staff()
            else:
                messagebox.showerror("Error", "Failed to add staff member")
                
        except Exception as e:
            messagebox.showerror("Error", f"Registration failed: {str(e)}")
    
    def clear_form(self):
        """Clear the registration form"""
        self.name_entry.delete(0, tk.END)
        self.age_entry.delete(0, tk.END)
        self.contact_entry.delete(0, tk.END)
        self.address_entry.delete(0, tk.END)
        self.salary_entry.delete(0, tk.END)
        self.salary_entry.insert(0, "50000")
    
    def load_staff(self):
        """Load staff into the treeview"""
        # Clear existing items
        for item in self.staff_tree.get_children():
            self.staff_tree.delete(item)
        
        # Filter staff by role
        filter_role = self.filter_role.get()
        staff_list = self.hospital.staff
        
        if filter_role != "All":
            staff_list = [s for s in staff_list if s.get_role() == filter_role]
        
        # Add staff to treeview
        for staff in staff_list:
            specialization = getattr(staff, 'specialization', 'N/A')
            if hasattr(specialization, 'value'):
                specialization = specialization.value
            
            department = getattr(staff, 'department', 'N/A')
            if hasattr(department, 'value'):
                department = department.value
            
            status = "Available" if staff.is_available else "Unavailable"
            
            self.staff_tree.insert('', 'end', values=(
                staff.staff_id,
                staff.name,
                staff.get_role(),
                department,
                specialization,
                staff.contact,
                status
            ))
    
    def view_doctor_schedule(self):
        """View doctor's appointment schedule"""
        doctor_name = self.doctor_var.get()
        if not doctor_name:
            return
        
        # Extract doctor name (remove specialization)
        doctor_name = doctor_name.split(' (')[0]
        
        # Find doctor
        doctor = None
        for doc in self.hospital.doctors:
            if doc.name == doctor_name:
                doctor = doc
                break
        
        if not doctor:
            messagebox.showerror("Error", "Doctor not found")
            return
        
        # Get doctor's appointments
        appointments = self.hospital.get_appointments_by_doctor(doctor.staff_id)
        
        # Clear and display schedule
        self.schedule_text.delete(1.0, tk.END)
        
        if not appointments:
            self.schedule_text.insert(tk.END, f"No appointments scheduled for Dr. {doctor.name}\n")
            return
        
        self.schedule_text.insert(tk.END, f"Appointment Schedule for Dr. {doctor.name}\n")
        self.schedule_text.insert(tk.END, f"Specialization: {doctor.specialization.value}\n")
        self.schedule_text.insert(tk.END, "="*50 + "\n\n")
        
        # Group by date
        appointments_by_date = {}
        for apt in appointments:
            date_str = apt.appointment_date.strftime('%Y-%m-%d')
            if date_str not in appointments_by_date:
                appointments_by_date[date_str] = []
            appointments_by_date[date_str].append(apt)
        
        # Display by date
        for date_str in sorted(appointments_by_date.keys()):
            self.schedule_text.insert(tk.END, f"Date: {date_str}\n")
            self.schedule_text.insert(tk.END, "-"*30 + "\n")
            
            for apt in sorted(appointments_by_date[date_str], key=lambda x: x.appointment_date):
                time_str = apt.appointment_date.strftime('%I:%M %p')
                status = apt.status.value
                self.schedule_text.insert(tk.END, 
                    f"  {time_str} - {apt.patient.name} ({status}) - {apt.reason}\n")
            
            self.schedule_text.insert(tk.END, "\n")