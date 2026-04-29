import tkinter as tk
from tkinter import ttk, messagebox
import tkinter.font as tkFont
from HOSPITAL_CORE import Appointment, AppointmentStatus
from UTILS import Validators, Helpers
from datetime import datetime, timedelta

class AppointmentManagement:
    """Complete Appointment Management Interface"""
    
    def __init__(self, parent, hospital, role):
        self.parent = parent
        self.hospital = hospital
        self.role = role
        self.setup_ui()
    
    def setup_ui(self):
        """Setup appointment management interface"""
        # Main container
        main_frame = tk.Frame(self.parent, bg='#ecf0f1')
        main_frame.pack(fill='both', expand=True, padx=20, pady=20)
        
        # Title
        title = tk.Label(
            main_frame,
            text="📅 Appointment Management",
            font=("Helvetica", 24, "bold"),
            fg='#2c3e50',
            bg='#ecf0f1'
        )
        title.pack(pady=(0, 20))
        
        # Create notebook for tabs
        notebook = ttk.Notebook(main_frame)
        notebook.pack(fill='both', expand=True)
        
        # Schedule Appointment Tab
        schedule_frame = tk.Frame(notebook, bg='#ecf0f1')
        notebook.add(schedule_frame, text='➕ Schedule Appointment')
        
        # View Appointments Tab
        view_frame = tk.Frame(notebook, bg='#ecf0f1')
        notebook.add(view_frame, text='📋 View Appointments')
        
        # Doctor Schedule Tab
        schedule_view_frame = tk.Frame(notebook, bg='#ecf0f1')
        notebook.add(schedule_view_frame, text='👨‍⚕️ Doctor Schedule')
        
        self.setup_schedule_tab(schedule_frame)
        self.setup_view_tab(view_frame)
        self.setup_schedule_view_tab(schedule_view_frame)
    
    def setup_schedule_tab(self, parent):
        """Setup appointment scheduling form"""
        form_frame = tk.Frame(parent, bg='white', relief='solid', bd=1)
        form_frame.pack(fill='both', expand=True, padx=20, pady=20)
        
        # Form fields
        fields_frame = tk.Frame(form_frame, bg='white')
        fields_frame.pack(fill='both', expand=True, padx=20, pady=10)
        
        # Patient Selection
        patient_frame = tk.Frame(fields_frame, bg='white')
        patient_frame.pack(fill='x', pady=5)
        
        tk.Label(patient_frame, text="Select Patient:*", font=("Helvetica", 11), 
                bg='white', fg='#2c3e50').pack(side='left')
        
        self.patient_var = tk.StringVar()
        patients = [f"{p.patient_id} - {p.name}" for p in self.hospital.active_patients]
        self.patient_combo = ttk.Combobox(patient_frame, textvariable=self.patient_var,
                                         values=patients, font=("Helvetica", 11), width=40,
                                         state="readonly")
        self.patient_combo.pack(side='right', padx=10)
        
        # Doctor Selection
        doctor_frame = tk.Frame(fields_frame, bg='white')
        doctor_frame.pack(fill='x', pady=5)
        
        tk.Label(doctor_frame, text="Select Doctor:*", font=("Helvetica", 11), 
                bg='white', fg='#2c3e50').pack(side='left')
        
        self.doctor_var = tk.StringVar()
        doctors = [f"{d.staff_id} - Dr. {d.name} ({d.specialization.value})" 
                  for d in self.hospital.doctors if d.is_available]
        self.doctor_combo = ttk.Combobox(doctor_frame, textvariable=self.doctor_var,
                                        values=doctors, font=("Helvetica", 11), width=40,
                                        state="readonly")
        self.doctor_combo.pack(side='right', padx=10)
        
        # Date Selection
        date_frame = tk.Frame(fields_frame, bg='white')
        date_frame.pack(fill='x', pady=5)
        
        tk.Label(date_frame, text="Appointment Date:*", font=("Helvetica", 11), 
                bg='white', fg='#2c3e50').pack(side='left')
        
        # Date entry with calendar
        self.date_var = tk.StringVar()
        self.date_entry = tk.Entry(date_frame, textvariable=self.date_var, 
                                  font=("Helvetica", 11), width=20)
        self.date_entry.pack(side='left', padx=10)
        self.date_entry.insert(0, datetime.now().strftime('%Y-%m-%d'))
        
        # Time Selection
        time_frame = tk.Frame(fields_frame, bg='white')
        time_frame.pack(fill='x', pady=5)
        
        tk.Label(time_frame, text="Appointment Time:*", font=("Helvetica", 11), 
                bg='white', fg='#2c3e50').pack(side='left')
        
        self.time_var = tk.StringVar(value="10:00")
        times = ["09:00", "10:00", "11:00", "12:00", "14:00", "15:00", "16:00", "17:00"]
        time_combo = ttk.Combobox(time_frame, textvariable=self.time_var,
                                 values=times, font=("Helvetica", 11), width=20,
                                 state="readonly")
        time_combo.pack(side='left', padx=10)
        
        # Reason
        reason_frame = tk.Frame(fields_frame, bg='white')
        reason_frame.pack(fill='x', pady=5)
        
        tk.Label(reason_frame, text="Reason:*", font=("Helvetica", 11), 
                bg='white', fg='#2c3e50').pack(side='left')
        
        self.reason_entry = tk.Entry(reason_frame, font=("Helvetica", 11), width=40)
        self.reason_entry.pack(side='right', padx=10)
        
        # Schedule Button
        button_frame = tk.Frame(form_frame, bg='white')
        button_frame.pack(fill='x', padx=20, pady=20)
        
        schedule_btn = tk.Button(
            button_frame,
            text="Schedule Appointment",
            command=self.schedule_appointment,
            font=("Helvetica", 12, "bold"),
            bg='#3498db',
            fg='white',
            padx=20,
            pady=10
        )
        schedule_btn.pack()
    
    def setup_view_tab(self, parent):
        """Setup appointments viewing interface"""
        # Filter frame
        filter_frame = tk.Frame(parent, bg='#ecf0f1')
        filter_frame.pack(fill='x', padx=20, pady=10)
        
        tk.Label(filter_frame, text="Filter by Status:", font=("Helvetica", 11), 
                bg='#ecf0f1').pack(side='left', padx=5)
        
        self.status_filter = tk.StringVar(value="All")
        statuses = ["All", "Scheduled", "Completed", "Cancelled", "In Progress"]
        
        for status in statuses:
            rb = tk.Radiobutton(
                filter_frame,
                text=status,
                variable=self.status_filter,
                value=status,
                font=("Helvetica", 10),
                bg='#ecf0f1',
                command=self.load_appointments
            )
            rb.pack(side='left', padx=10)
        
        # Refresh button
        refresh_btn = tk.Button(
            filter_frame,
            text="Refresh",
            command=self.load_appointments,
            font=("Helvetica", 10),
            bg='#3498db',
            fg='white'
        )
        refresh_btn.pack(side='right', padx=5)
        
        # Appointments list
        list_frame = tk.Frame(parent, bg='white', relief='solid', bd=1)
        list_frame.pack(fill='both', expand=True, padx=20, pady=10)
        
        # Treeview for appointments list
        columns = ('ID', 'Patient', 'Doctor', 'Date & Time', 'Reason', 'Status')
        self.appointment_tree = ttk.Treeview(list_frame, columns=columns, show='headings', height=15)
        
        # Define headings
        for col in columns:
            self.appointment_tree.heading(col, text=col)
            self.appointment_tree.column(col, width=120)
        
        # Scrollbar
        scrollbar = ttk.Scrollbar(list_frame, orient=tk.VERTICAL, command=self.appointment_tree.yview)
        self.appointment_tree.configure(yscrollcommand=scrollbar.set)
        
        self.appointment_tree.pack(side='left', fill='both', expand=True)
        scrollbar.pack(side='right', fill='y')
        
        # Action buttons frame
        action_frame = tk.Frame(parent, bg='#ecf0f1')
        action_frame.pack(fill='x', padx=20, pady=10)
        
        # Buttons based on role
        if self.role in ["Receptionist", "Admin"]:
            cancel_btn = tk.Button(
                action_frame,
                text="Cancel Appointment",
                command=self.cancel_appointment,
                font=("Helvetica", 10),
                bg='#e74c3c',
                fg='white'
            )
            cancel_btn.pack(side='left', padx=5)
            
            reschedule_btn = tk.Button(
                action_frame,
                text="Reschedule",
                command=self.reschedule_appointment,
                font=("Helvetica", 10),
                bg='#f39c12',
                fg='white'
            )
            reschedule_btn.pack(side='left', padx=5)
        
        if self.role == "Doctor":
            start_btn = tk.Button(
                action_frame,
                text="Start Appointment",
                command=self.start_appointment,
                font=("Helvetica", 10),
                bg='#27ae60',
                fg='white'
            )
            start_btn.pack(side='left', padx=5)
            
            complete_btn = tk.Button(
                action_frame,
                text="Complete Appointment",
                command=self.complete_appointment,
                font=("Helvetica", 10),
                bg='#3498db',
                fg='white'
            )
            complete_btn.pack(side='left', padx=5)
        
        # Load appointments
        self.load_appointments()
    
    def setup_schedule_view_tab(self, parent):
        """Setup doctor schedule viewing interface"""
        schedule_frame = tk.Frame(parent, bg='white', relief='solid', bd=1)
        schedule_frame.pack(fill='both', expand=True, padx=20, pady=20)
        
        # Doctor selection
        doctor_frame = tk.Frame(schedule_frame, bg='white')
        doctor_frame.pack(fill='x', padx=20, pady=10)
        
        tk.Label(doctor_frame, text="Select Doctor:", font=("Helvetica", 12), 
                bg='white').pack(side='left')
        
        self.schedule_doctor_var = tk.StringVar()
        doctors = [f"Dr. {d.name} ({d.specialization.value})" for d in self.hospital.doctors]
        doctor_combo = ttk.Combobox(doctor_frame, textvariable=self.schedule_doctor_var,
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
    
    def schedule_appointment(self):
        """Schedule a new appointment"""
        # Get form data
        patient_str = self.patient_var.get()
        doctor_str = self.doctor_var.get()
        date_str = self.date_var.get()
        time_str = self.time_var.get()
        reason = self.reason_entry.get().strip()
        
        # Validation
        if not all([patient_str, doctor_str, date_str, time_str]):
            messagebox.showerror("Error", "Please fill all required fields")
            return
        
        if not Validators.validate_date(date_str):
            messagebox.showerror("Error", "Invalid date format (YYYY-MM-DD)")
            return
        
        if not Validators.validate_time(time_str):
            messagebox.showerror("Error", "Invalid time format (HH:MM)")
            return
        
        try:
            # Extract IDs
            patient_id = patient_str.split(' - ')[0]
            doctor_id = doctor_str.split(' - ')[0]
            
            # Create datetime object
            appointment_datetime = Helpers.parse_datetime(date_str, time_str)
            
            # Check if appointment is in the future
            if appointment_datetime < datetime.now():
                messagebox.showerror("Error", "Appointment date/time must be in the future")
                return
            
            # Schedule appointment
            appointment = self.hospital.schedule_appointment(
                patient_id, doctor_id, appointment_datetime, reason
            )
            
            if appointment:
                messagebox.showinfo("Success", 
                                  f"Appointment scheduled successfully!\n"
                                  f"Appointment ID: {appointment.appointment_id}\n"
                                  f"Date: {appointment_datetime.strftime('%d-%m-%Y %H:%M')}")
                self.clear_schedule_form()
                self.load_appointments()
            else:
                messagebox.showerror("Error", "Failed to schedule appointment")
                
        except Exception as e:
            messagebox.showerror("Error", f"Scheduling failed: {str(e)}")
    
    def clear_schedule_form(self):
        """Clear the scheduling form"""
        self.patient_var.set("")
        self.doctor_var.set("")
        self.date_var.set(datetime.now().strftime('%Y-%m-%d'))
        self.time_var.set("10:00")
        self.reason_entry.delete(0, tk.END)
    
    def load_appointments(self):
        """Load appointments into the treeview"""
        # Clear existing items
        for item in self.appointment_tree.get_children():
            self.appointment_tree.delete(item)
        
        # Filter appointments by status
        status_filter = self.status_filter.get()
        appointments = self.hospital.appointments
        
        if status_filter != "All":
            appointments = [a for a in appointments if a.status.value == status_filter]
        
        # Add appointments to treeview
        for appointment in appointments:
            self.appointment_tree.insert('', 'end', values=(
                appointment.appointment_id,
                appointment.patient.name,
                appointment.doctor.name,
                appointment.appointment_date.strftime('%d-%m-%Y %H:%M'),
                appointment.reason,
                appointment.status.value
            ))
    
    def cancel_appointment(self):
        """Cancel selected appointment"""
        selection = self.appointment_tree.selection()
        if not selection:
            messagebox.showwarning("Warning", "Please select an appointment")
            return
        
        item = self.appointment_tree.item(selection[0])
        appointment_id = item['values'][0]
        patient_name = item['values'][1]
        
        if messagebox.askyesno("Confirm Cancellation", f"Cancel appointment with {patient_name}?"):
            # Find and cancel the appointment
            for appointment in self.hospital.appointments:
                if appointment.appointment_id == appointment_id:
                    appointment.mark_cancelled("Cancelled by user")
                    # Update in database
                    self.hospital.db_manager.save_appointment(appointment.to_dict())
                    messagebox.showinfo("Success", "Appointment cancelled successfully")
                    self.load_appointments()
                    return
            
            messagebox.showerror("Error", "Appointment not found")
    
    def reschedule_appointment(self):
        """Reschedule selected appointment"""
        selection = self.appointment_tree.selection()
        if not selection:
            messagebox.showwarning("Warning", "Please select an appointment")
            return
        
        item = self.appointment_tree.item(selection[0])
        appointment_id = item['values'][0]
        
        # Create reschedule dialog
        dialog = tk.Toplevel(self.parent)
        dialog.title("Reschedule Appointment")
        dialog.geometry("300x200")
        dialog.configure(bg='white')
        
        tk.Label(dialog, text="New Date (YYYY-MM-DD):", font=("Helvetica", 11), 
                bg='white').pack(pady=10)
        
        new_date_var = tk.StringVar(value=datetime.now().strftime('%Y-%m-%d'))
        new_date_entry = tk.Entry(dialog, textvariable=new_date_var, font=("Helvetica", 11))
        new_date_entry.pack(pady=5)
        
        tk.Label(dialog, text="New Time (HH:MM):", font=("Helvetica", 11), 
                bg='white').pack(pady=10)
        
        new_time_var = tk.StringVar(value="10:00")
        times = ["09:00", "10:00", "11:00", "12:00", "14:00", "15:00", "16:00", "17:00"]
        new_time_combo = ttk.Combobox(dialog, textvariable=new_time_var, values=times,
                                     state="readonly", font=("Helvetica", 11))
        new_time_combo.pack(pady=5)
        
        def confirm_reschedule():
            new_date = new_date_var.get()
            new_time = new_time_var.get()
            
            if not Validators.validate_date(new_date) or not Validators.validate_time(new_time):
                messagebox.showerror("Error", "Invalid date or time format")
                return
            
            try:
                new_datetime = Helpers.parse_datetime(new_date, new_time)
                
                # Find and reschedule appointment
                for appointment in self.hospital.appointments:
                    if appointment.appointment_id == appointment_id:
                        appointment.reschedule(new_datetime)
                        # Update in database
                        self.hospital.db_manager.save_appointment(appointment.to_dict())
                        messagebox.showinfo("Success", "Appointment rescheduled successfully")
                        dialog.destroy()
                        self.load_appointments()
                        return
                
                messagebox.showerror("Error", "Appointment not found")
                
            except Exception as e:
                messagebox.showerror("Error", f"Rescheduling failed: {str(e)}")
        
        confirm_btn = tk.Button(dialog, text="Reschedule", command=confirm_reschedule,
                               font=("Helvetica", 11, "bold"), bg='#3498db', fg='white')
        confirm_btn.pack(pady=20)
    
    def start_appointment(self):
        """Mark appointment as in progress (Doctor only)"""
        selection = self.appointment_tree.selection()
        if not selection:
            messagebox.showwarning("Warning", "Please select an appointment")
            return
        
        item = self.appointment_tree.item(selection[0])
        appointment_id = item['values'][0]
        
        # Find and update the appointment
        for appointment in self.hospital.appointments:
            if appointment.appointment_id == appointment_id:
                appointment.mark_in_progress()
                # Update in database
                self.hospital.db_manager.save_appointment(appointment.to_dict())
                messagebox.showinfo("Success", "Appointment marked as in progress")
                self.load_appointments()
                return
        
        messagebox.showerror("Error", "Appointment not found")
    
    def complete_appointment(self):
        """Mark appointment as completed (Doctor only)"""
        selection = self.appointment_tree.selection()
        if not selection:
            messagebox.showwarning("Warning", "Please select an appointment")
            return
        
        item = self.appointment_tree.item(selection[0])
        appointment_id = item['values'][0]
        
        # Find and update the appointment
        for appointment in self.hospital.appointments:
            if appointment.appointment_id == appointment_id:
                appointment.mark_completed("Appointment completed successfully")
                # Update in database
                self.hospital.db_manager.save_appointment(appointment.to_dict())
                messagebox.showinfo("Success", "Appointment marked as completed")
                self.load_appointments()
                return
        
        messagebox.showerror("Error", "Appointment not found")
    
    def view_doctor_schedule(self):
        """View doctor's appointment schedule"""
        doctor_name = self.schedule_doctor_var.get()
        if not doctor_name:
            return
        
        # Extract doctor name
        doctor_name = doctor_name.split(' (')[0].replace('Dr. ', '')
        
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
                patient_name = apt.patient.name
                self.schedule_text.insert(tk.END, 
                    f"  {time_str} - {patient_name} ({status})\n")
                if apt.reason:
                    self.schedule_text.insert(tk.END, f"     Reason: {apt.reason}\n")
            
            self.schedule_text.insert(tk.END, "\n")