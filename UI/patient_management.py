import tkinter as tk
from tkinter import ttk, messagebox
import tkinter.font as tkFont
from HOSPITAL_CORE import PatientType, OPDPatient, IPDPatient, EmergencyPatient
from UTILS import Validators

class PatientManagement:
    """Complete Patient Management Interface"""
    
    def __init__(self, parent, hospital, role):
        self.parent = parent
        self.hospital = hospital
        self.role = role
        self.setup_ui()
    
    def setup_ui(self):
        """Setup patient management interface"""
        # Main container
        main_frame = tk.Frame(self.parent, bg='#ecf0f1')
        main_frame.pack(fill='both', expand=True, padx=20, pady=20)
        
        # Title
        title = tk.Label(
            main_frame,
            text="👥 Patient Management",
            font=("Helvetica", 24, "bold"),
            fg='#2c3e50',
            bg='#ecf0f1'
        )
        title.pack(pady=(0, 20))
        
        # Create notebook for tabs
        notebook = ttk.Notebook(main_frame)
        notebook.pack(fill='both', expand=True)
        
        # Register Patient Tab
        register_frame = tk.Frame(notebook, bg='#ecf0f1')
        notebook.add(register_frame, text='➕ Register Patient')
        
        # View Patients Tab
        view_frame = tk.Frame(notebook, bg='#ecf0f1')
        notebook.add(view_frame, text='📋 View Patients')
        
        # Medical Records Tab
        records_frame = tk.Frame(notebook, bg='#ecf0f1')
        notebook.add(records_frame, text='📝 Medical Records')
        
        self.setup_register_tab(register_frame)
        self.setup_view_tab(view_frame)
        self.setup_medical_records_tab(records_frame)
    
    def setup_register_tab(self, parent):
        """Setup patient registration form"""
        form_frame = tk.Frame(parent, bg='white', relief='solid', bd=1)
        form_frame.pack(fill='both', expand=True, padx=20, pady=20)
        
        # Patient Type Selection
        type_frame = tk.Frame(form_frame, bg='white')
        type_frame.pack(fill='x', padx=20, pady=10)
        
        type_label = tk.Label(
            type_frame,
            text="Patient Type:",
            font=("Helvetica", 12, "bold"),
            fg='#2c3e50',
            bg='white'
        )
        type_label.pack(side='left')
        
        self.patient_type = tk.StringVar(value="OPD")
        
        types = [("OPD (Outpatient)", "OPD"), 
                ("IPD (Inpatient)", "IPD"), 
                ("Emergency", "Emergency")]
        
        for text, value in types:
            rb = tk.Radiobutton(
                type_frame,
                text=text,
                variable=self.patient_type,
                value=value,
                font=("Helvetica", 11),
                fg='#2c3e50',
                bg='white',
                command=self.on_patient_type_change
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
        
        # Special Fields Frame (for IPD and Emergency)
        self.special_frame = tk.Frame(fields_frame, bg='white')
        self.special_frame.pack(fill='x', pady=5)
        
        # Register Button
        button_frame = tk.Frame(form_frame, bg='white')
        button_frame.pack(fill='x', padx=20, pady=20)
        
        register_btn = tk.Button(
            button_frame,
            text="Register Patient",
            command=self.register_patient,
            font=("Helvetica", 12, "bold"),
            bg='#27ae60',
            fg='white',
            padx=20,
            pady=10
        )
        register_btn.pack()
        
        # Set initial special fields
        self.on_patient_type_change()
    
    def on_patient_type_change(self):
        """Update form based on patient type selection"""
        # Clear special fields
        for widget in self.special_frame.winfo_children():
            widget.destroy()
        
        patient_type = self.patient_type.get()
        
        if patient_type == "IPD":
            tk.Label(self.special_frame, text="Room Number:*", font=("Helvetica", 11), 
                    bg='white', fg='#2c3e50').pack(side='left')
            self.room_entry = tk.Entry(self.special_frame, font=("Helvetica", 11), width=40)
            self.room_entry.pack(side='right', padx=10)
            self.room_entry.insert(0, "101")
            
        elif patient_type == "Emergency":
            tk.Label(self.special_frame, text="Emergency Type:*", font=("Helvetica", 11), 
                    bg='white', fg='#2c3e50').pack(side='left')
            self.emergency_type = ttk.Combobox(self.special_frame, 
                                             values=["Accident", "Heart Attack", "Stroke", 
                                                    "Respiratory", "Other"], 
                                             font=("Helvetica", 11),
                                             width=37)
            self.emergency_type.pack(side='right', padx=10)
            self.emergency_type.set("Accident")
    
    def setup_view_tab(self, parent):
        """Setup patient viewing interface"""
        # Search and filter frame
        search_frame = tk.Frame(parent, bg='#ecf0f1')
        search_frame.pack(fill='x', padx=20, pady=10)
        
        tk.Label(search_frame, text="Search:", font=("Helvetica", 11), 
                bg='#ecf0f1').pack(side='left', padx=5)
        
        self.search_var = tk.StringVar()
        search_entry = tk.Entry(search_frame, textvariable=self.search_var, 
                               font=("Helvetica", 11), width=30)
        search_entry.pack(side='left', padx=5)
        search_entry.bind('<KeyRelease>', self.filter_patients)
        
        # Filter by type
        tk.Label(search_frame, text="Filter:", font=("Helvetica", 11), 
                bg='#ecf0f1').pack(side='left', padx=(20,5))
        
        self.filter_type = tk.StringVar(value="All")
        types = ["All", "OPD", "IPD", "Emergency"]
        type_combo = ttk.Combobox(search_frame, textvariable=self.filter_type,
                                 values=types, state="readonly", width=15)
        type_combo.pack(side='left', padx=5)
        type_combo.bind('<<ComboboxSelected>>', self.filter_patients)
        
        # Refresh button
        refresh_btn = tk.Button(
            search_frame,
            text="Refresh",
            command=self.load_patients,
            font=("Helvetica", 10),
            bg='#3498db',
            fg='white'
        )
        refresh_btn.pack(side='right', padx=5)
        
        # Patient list
        list_frame = tk.Frame(parent, bg='white', relief='solid', bd=1)
        list_frame.pack(fill='both', expand=True, padx=20, pady=10)
        
        # Treeview for patient list
        columns = ('ID', 'Name', 'Age', 'Type', 'Contact', 'Status', 'Admission Date')
        self.patient_tree = ttk.Treeview(list_frame, columns=columns, show='headings', height=15)
        
        # Define headings
        for col in columns:
            self.patient_tree.heading(col, text=col)
            self.patient_tree.column(col, width=120)
        
        # Scrollbar
        scrollbar = ttk.Scrollbar(list_frame, orient=tk.VERTICAL, command=self.patient_tree.yview)
        self.patient_tree.configure(yscrollcommand=scrollbar.set)
        
        self.patient_tree.pack(side='left', fill='both', expand=True)
        scrollbar.pack(side='right', fill='y')
        
        # Action buttons frame
        action_frame = tk.Frame(parent, bg='#ecf0f1')
        action_frame.pack(fill='x', padx=20, pady=10)
        
        # Buttons
        view_btn = tk.Button(
            action_frame,
            text="View Details",
            command=self.view_patient_details,
            font=("Helvetica", 10),
            bg='#3498db',
            fg='white'
        )
        view_btn.pack(side='left', padx=5)
        
        discharge_btn = tk.Button(
            action_frame,
            text="Discharge Patient",
            command=self.discharge_patient,
            font=("Helvetica", 10),
            bg='#e74c3c',
            fg='white'
        )
        discharge_btn.pack(side='left', padx=5)
        
        # Load patients
        self.load_patients()
    
    def setup_medical_records_tab(self, parent):
        """Setup medical records interface"""
        # Patient selection
        selection_frame = tk.Frame(parent, bg='#ecf0f1')
        selection_frame.pack(fill='x', padx=20, pady=10)
        
        tk.Label(selection_frame, text="Select Patient:", font=("Helvetica", 11), 
                bg='#ecf0f1').pack(side='left')
        
        self.record_patient_var = tk.StringVar()
        patients = [f"{p.patient_id} - {p.name}" for p in self.hospital.patients]
        patient_combo = ttk.Combobox(selection_frame, textvariable=self.record_patient_var,
                                    values=patients, state="readonly", width=40)
        patient_combo.pack(side='left', padx=10)
        patient_combo.bind('<<ComboboxSelected>>', self.load_medical_records)
        
        # Medical records display
        records_frame = tk.Frame(parent, bg='white', relief='solid', bd=1)
        records_frame.pack(fill='both', expand=True, padx=20, pady=10)
        
        # Text widget for records
        self.records_text = tk.Text(records_frame, height=20, font=("Helvetica", 11),
                                   bg='#f8f9fa', fg='#2c3e50')
        self.records_text.pack(fill='both', expand=True, padx=10, pady=10)
        
        # Initial message
        self.records_text.insert(tk.END, "Select a patient to view medical records")
    
    def register_patient(self):
        """Register a new patient"""
        # Get form data
        name = self.name_entry.get().strip()
        age = self.age_entry.get().strip()
        contact = self.contact_entry.get().strip()
        address = self.address_entry.get().strip()
        patient_type = self.patient_type.get()
        
        # Validation
        if not all([name, age, contact, address]):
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
            
            # Create patient based on type
            if patient_type == "OPD":
                patient = OPDPatient(name, age_int, contact, address)
            elif patient_type == "IPD":
                room = getattr(self, 'room_entry', None)
                if not room or not room.get().strip():
                    messagebox.showerror("Error", "Room number required for IPD patients")
                    return
                patient = IPDPatient(name, age_int, contact, address, room.get().strip())
            else:  # Emergency
                emergency_type = getattr(self, 'emergency_type', None)
                if not emergency_type:
                    messagebox.showerror("Error", "Emergency type required")
                    return
                patient = EmergencyPatient(name, age_int, contact, address, emergency_type.get())
            
            # Add to hospital
            if self.hospital.add_patient(patient):
                messagebox.showinfo("Success", f"Patient registered successfully!\nPatient ID: {patient.patient_id}")
                self.clear_form()
                self.load_patients()
            else:
                messagebox.showerror("Error", "Failed to register patient")
                
        except Exception as e:
            messagebox.showerror("Error", f"Registration failed: {str(e)}")
    
    def clear_form(self):
        """Clear the registration form"""
        self.name_entry.delete(0, tk.END)
        self.age_entry.delete(0, tk.END)
        self.contact_entry.delete(0, tk.END)
        self.address_entry.delete(0, tk.END)
        
        if hasattr(self, 'room_entry'):
            self.room_entry.delete(0, tk.END)
            self.room_entry.insert(0, "101")
        
        if hasattr(self, 'emergency_type'):
            self.emergency_type.set("Accident")
    
    def load_patients(self):
        """Load patients into the treeview"""
        # Clear existing items
        for item in self.patient_tree.get_children():
            self.patient_tree.delete(item)
        
        # Add patients
        for patient in self.hospital.patients:
            status = "Active" if patient.is_active else "Discharged"
            admission_date = patient._admission_date.strftime('%d-%m-%Y')
            
            self.patient_tree.insert('', 'end', values=(
                patient.patient_id,
                patient.name,
                patient.age,
                patient.patient_type.value,
                patient.contact,
                status,
                admission_date
            ))
    
    def filter_patients(self, event=None):
        """Filter patients based on search text and type"""
        search_text = self.search_var.get().lower()
        filter_type = self.filter_type.get()
        
        for item in self.patient_tree.get_children():
            values = self.patient_tree.item(item)['values']
            patient_type_match = (filter_type == "All" or values[3] == filter_type)
            search_match = (search_text in str(values[0]).lower() or 
                          search_text in str(values[1]).lower() or 
                          search_text in str(values[3]).lower())
            
            if patient_type_match and search_match:
                self.patient_tree.item(item, tags=('match',))
            else:
                self.patient_tree.item(item, tags=('nomatch',))
    
    def view_patient_details(self):
        """View detailed patient information"""
        selection = self.patient_tree.selection()
        if not selection:
            messagebox.showwarning("Warning", "Please select a patient")
            return
        
        item = self.patient_tree.item(selection[0])
        patient_id = item['values'][0]
        
        patient = self.hospital.get_patient_by_id(patient_id)
        if not patient:
            messagebox.showerror("Error", "Patient not found")
            return
        
        # Show patient details
        details = f"Patient Details:\n\n"
        details += f"ID: {patient.patient_id}\n"
        details += f"Name: {patient.name}\n"
        details += f"Age: {patient.age}\n"
        details += f"Type: {patient.patient_type.value}\n"
        details += f"Contact: {patient.contact}\n"
        details += f"Address: {patient.address}\n"
        details += f"Status: {'Active' if patient.is_active else 'Discharged'}\n"
        details += f"Admission Date: {patient._admission_date.strftime('%d-%m-%Y %H:%M')}\n"
        
        if hasattr(patient, 'room_number'):
            details += f"Room: {patient.room_number}\n"
        if hasattr(patient, 'emergency_type'):
            details += f"Emergency Type: {patient.emergency_type}\n"
        
        messagebox.showinfo("Patient Details", details)
    
    def discharge_patient(self):
        """Discharge selected patient"""
        selection = self.patient_tree.selection()
        if not selection:
            messagebox.showwarning("Warning", "Please select a patient")
            return
        
        item = self.patient_tree.item(selection[0])
        patient_id = item['values'][0]
        patient_name = item['values'][1]
        
        if messagebox.askyesno("Confirm Discharge", f"Discharge patient {patient_name}?"):
            if self.hospital.discharge_patient(patient_id):
                messagebox.showinfo("Success", "Patient discharged successfully")
                self.load_patients()
            else:
                messagebox.showerror("Error", "Failed to discharge patient")
    
    def load_medical_records(self, event=None):
        """Load medical records for selected patient"""
        patient_str = self.record_patient_var.get()
        if not patient_str:
            return
        
        patient_id = patient_str.split(' - ')[0]
        patient = self.hospital.get_patient_by_id(patient_id)
        
        if not patient:
            return
        
        # Clear and display records
        self.records_text.delete(1.0, tk.END)
        
        records = self.hospital.get_medical_records_by_patient(patient_id)
        
        if not records:
            self.records_text.insert(tk.END, f"No medical records found for {patient.name}")
            return
        
        self.records_text.insert(tk.END, f"Medical Records for {patient.name}\n")
        self.records_text.insert(tk.END, "="*50 + "\n\n")
        
        for record in records:
            self.records_text.insert(tk.END, f"Record ID: {record.record_id}\n")
            self.records_text.insert(tk.END, f"Doctor: {record.doctor.name}\n")
            self.records_text.insert(tk.END, f"Date: {record._creation_date.strftime('%d-%m-%Y %H:%M')}\n")
            
            if record.get_diagnosis():
                self.records_text.insert(tk.END, f"Diagnosis: {record.get_diagnosis()}\n")
            
            symptoms = record.get_symptoms()
            if symptoms:
                self.records_text.insert(tk.END, "Symptoms:\n")
                for symptom in symptoms:
                    self.records_text.insert(tk.END, f"  - {symptom['symptom']}\n")
            
            prescriptions = record.get_prescriptions()
            if prescriptions:
                self.records_text.insert(tk.END, "Prescriptions:\n")
                for prescription in prescriptions:
                    self.records_text.insert(tk.END, f"  - {prescription['medicine']}: {prescription['dosage']}\n")
            
            self.records_text.insert(tk.END, "\n" + "-"*30 + "\n\n")