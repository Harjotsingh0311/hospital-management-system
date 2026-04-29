import tkinter as tk
from tkinter import ttk, messagebox
import tkinter.font as tkFont
from HOSPITAL_CORE import OPDPatient, IPDBill, EmergencyBill
from UTILS import Validators, Helpers

class BillingManagement:
    """Billing and Payment Management Interface"""
    
    def __init__(self, parent, hospital, role):
        self.parent = parent
        self.hospital = hospital
        self.role = role
        self.current_bill = None
        self.setup_ui()
    
    def setup_ui(self):
        """Setup billing management interface"""
        # Main container
        main_frame = tk.Frame(self.parent, bg='#ecf0f1')
        main_frame.pack(fill='both', expand=True, padx=20, pady=20)
        
        # Title
        title = tk.Label(
            main_frame,
            text="💰 Billing Management",
            font=("Helvetica", 24, "bold"),
            fg='#2c3e50',
            bg='#ecf0f1'
        )
        title.pack(pady=(0, 20))
        
        # Create notebook for tabs
        notebook = ttk.Notebook(main_frame)
        notebook.pack(fill='both', expand=True)
        
        # Create Bill Tab
        create_frame = tk.Frame(notebook, bg='#ecf0f1')
        notebook.add(create_frame, text='➕ Create Bill')
        
        # View Bills Tab
        view_frame = tk.Frame(notebook, bg='#ecf0f1')
        notebook.add(view_frame, text='📋 View Bills')
        
        # Payment Tab
        payment_frame = tk.Frame(notebook, bg='#ecf0f1')
        notebook.add(payment_frame, text='💳 Make Payment')
        
        self.setup_create_bill_tab(create_frame)
        self.setup_view_bills_tab(view_frame)
        self.setup_payment_tab(payment_frame)
    
    def setup_create_bill_tab(self, parent):
        """Setup bill creation interface"""
        form_frame = tk.Frame(parent, bg='white', relief='solid', bd=1)
        form_frame.pack(fill='both', expand=True, padx=20, pady=20)
        
        # Patient Selection
        patient_frame = tk.Frame(form_frame, bg='white')
        patient_frame.pack(fill='x', padx=20, pady=10)
        
        tk.Label(patient_frame, text="Select Patient:*", font=("Helvetica", 12, "bold"), 
                bg='white', fg='#2c3e50').pack(side='left')
        
        self.patient_var = tk.StringVar()
        patients = [f"{p.patient_id} - {p.name} ({p.patient_type.value})" 
                   for p in self.hospital.active_patients]
        self.patient_combo = ttk.Combobox(patient_frame, textvariable=self.patient_var,
                                         values=patients, font=("Helvetica", 11), width=40,
                                         state="readonly")
        self.patient_combo.pack(side='left', padx=10)
        self.patient_combo.bind('<<ComboboxSelected>>', self.on_patient_select)
        
        # Bill Type
        type_frame = tk.Frame(form_frame, bg='white')
        type_frame.pack(fill='x', padx=20, pady=10)
        
        tk.Label(type_frame, text="Bill Type:*", font=("Helvetica", 12, "bold"), 
                bg='white', fg='#2c3e50').pack(side='left')
        
        self.bill_type = tk.StringVar(value="OPD")
        types = [("OPD Bill", "OPD"), 
                ("IPD Bill", "IPD"), 
                ("Emergency Bill", "Emergency")]
        
        for text, value in types:
            rb = tk.Radiobutton(
                type_frame,
                text=text,
                variable=self.bill_type,
                value=value,
                font=("Helvetica", 11),
                fg='#2c3e50',
                bg='white',
                command=self.on_bill_type_change
            )
            rb.pack(side='left', padx=20)
        
        # Bill Items Frame
        items_frame = tk.Frame(form_frame, bg='white')
        items_frame.pack(fill='both', expand=True, padx=20, pady=10)
        
        # Items header
        header_frame = tk.Frame(items_frame, bg='white')
        header_frame.pack(fill='x')
        
        headers = ['Description', 'Amount', 'Quantity', 'Action']
        for i, header in enumerate(headers):
            label = tk.Label(header_frame, text=header, font=("Helvetica", 11, "bold"),
                           bg='white', fg='#2c3e50', width=15)
            label.grid(row=0, column=i, padx=2, pady=5)
        
        # Items list
        self.items_list_frame = tk.Frame(items_frame, bg='white')
        self.items_list_frame.pack(fill='both', expand=True)
        
        # Add item form
        add_item_frame = tk.Frame(items_frame, bg='white')
        add_item_frame.pack(fill='x', pady=10)
        
        self.desc_entry = tk.Entry(add_item_frame, font=("Helvetica", 11), width=20)
        self.desc_entry.grid(row=0, column=0, padx=2)
        
        self.amount_entry = tk.Entry(add_item_frame, font=("Helvetica", 11), width=15)
        self.amount_entry.grid(row=0, column=1, padx=2)
        
        self.quantity_entry = tk.Entry(add_item_frame, font=("Helvetica", 11), width=10)
        self.quantity_entry.insert(0, "1")
        self.quantity_entry.grid(row=0, column=2, padx=2)
        
        add_btn = tk.Button(
            add_item_frame,
            text="Add Item",
            command=self.add_bill_item,
            font=("Helvetica", 10, "bold"),
            bg='#27ae60',
            fg='white'
        )
        add_btn.grid(row=0, column=3, padx=2)
        
        # Special charges frame
        self.special_charges_frame = tk.Frame(form_frame, bg='white')
        self.special_charges_frame.pack(fill='x', padx=20, pady=10)
        
        # Bill summary
        summary_frame = tk.Frame(form_frame, bg='#f8f9fa', relief='solid', bd=1)
        summary_frame.pack(fill='x', padx=20, pady=10)
        
        self.summary_label = tk.Label(
            summary_frame,
            text="Total Amount: ₹0.00",
            font=("Helvetica", 14, "bold"),
            fg='#2c3e50',
            bg='#f8f9fa'
        )
        self.summary_label.pack(pady=10)
        
        # Create Bill Button
        button_frame = tk.Frame(form_frame, bg='white')
        button_frame.pack(fill='x', padx=20, pady=20)
        
        create_btn = tk.Button(
            button_frame,
            text="Create Bill",
            command=self.create_bill,
            font=("Helvetica", 12, "bold"),
            bg='#3498db',
            fg='white',
            padx=20,
            pady=10
        )
        create_btn.pack()
        
        # Initialize
        self.bill_items = []
        self.on_bill_type_change()
    
    def setup_view_bills_tab(self, parent):
        """Setup bills viewing interface"""
        # Filter frame
        filter_frame = tk.Frame(parent, bg='#ecf0f1')
        filter_frame.pack(fill='x', padx=20, pady=10)
        
        tk.Label(filter_frame, text="Filter by Status:", font=("Helvetica", 11), 
                bg='#ecf0f1').pack(side='left', padx=5)
        
        self.bill_filter = tk.StringVar(value="All")
        statuses = ["All", "Pending", "Partially Paid", "Paid"]
        
        for status in statuses:
            rb = tk.Radiobutton(
                filter_frame,
                text=status,
                variable=self.bill_filter,
                value=status,
                font=("Helvetica", 10),
                bg='#ecf0f1',
                command=self.load_bills
            )
            rb.pack(side='left', padx=10)
        
        # Bills list
        list_frame = tk.Frame(parent, bg='white', relief='solid', bd=1)
        list_frame.pack(fill='both', expand=True, padx=20, pady=10)
        
        # Treeview for bills list
        columns = ('Bill ID', 'Patient', 'Type', 'Total Amount', 'Paid', 'Balance', 'Status')
        self.bills_tree = ttk.Treeview(list_frame, columns=columns, show='headings', height=15)
        
        # Define headings
        for col in columns:
            self.bills_tree.heading(col, text=col)
            self.bills_tree.column(col, width=100)
        
        # Scrollbar
        scrollbar = ttk.Scrollbar(list_frame, orient=tk.VERTICAL, command=self.bills_tree.yview)
        self.bills_tree.configure(yscrollcommand=scrollbar.set)
        
        self.bills_tree.pack(side='left', fill='both', expand=True)
        scrollbar.pack(side='right', fill='y')
        
        # Load bills
        self.load_bills()
    
    def setup_payment_tab(self, parent):
        """Setup payment processing interface"""
        payment_frame = tk.Frame(parent, bg='white', relief='solid', bd=1)
        payment_frame.pack(fill='both', expand=True, padx=20, pady=20)
        
        # Bill selection
        bill_frame = tk.Frame(payment_frame, bg='white')
        bill_frame.pack(fill='x', padx=20, pady=10)
        
        tk.Label(bill_frame, text="Select Bill:*", font=("Helvetica", 12, "bold"), 
                bg='white', fg='#2c3e50').pack(side='left')
        
        self.payment_bill_var = tk.StringVar()
        self.payment_bill_combo = ttk.Combobox(bill_frame, textvariable=self.payment_bill_var,
                                              font=("Helvetica", 11), width=40,
                                              state="readonly")
        self.payment_bill_combo.pack(side='left', padx=10)
        self.payment_bill_combo.bind('<<ComboboxSelected>>', self.on_payment_bill_select)
        
        # Bill details
        self.bill_details_text = tk.Text(payment_frame, height=8, font=("Helvetica", 11),
                                       bg='#f8f9fa', fg='#2c3e50')
        self.bill_details_text.pack(fill='x', padx=20, pady=10)
        
        # Payment amount
        amount_frame = tk.Frame(payment_frame, bg='white')
        amount_frame.pack(fill='x', padx=20, pady=10)
        
        tk.Label(amount_frame, text="Payment Amount (₹):*", font=("Helvetica", 12, "bold"), 
                bg='white', fg='#2c3e50').pack(side='left')
        
        self.payment_amount_entry = tk.Entry(amount_frame, font=("Helvetica", 11), width=20)
        self.payment_amount_entry.pack(side='left', padx=10)
        
        # Payment method
        method_frame = tk.Frame(payment_frame, bg='white')
        method_frame.pack(fill='x', padx=20, pady=10)
        
        tk.Label(method_frame, text="Payment Method:*", font=("Helvetica", 12, "bold"), 
                bg='white', fg='#2c3e50').pack(side='left')
        
        self.payment_method = tk.StringVar(value="Cash")
        methods = [("Cash", "Cash"), ("Card", "Card"), ("UPI", "UPI"), ("Insurance", "Insurance")]
        
        for text, value in methods:
            rb = tk.Radiobutton(
                method_frame,
                text=text,
                variable=self.payment_method,
                value=value,
                font=("Helvetica", 11),
                fg='#2c3e50',
                bg='white'
            )
            rb.pack(side='left', padx=20)
        
        # Process Payment Button
        button_frame = tk.Frame(payment_frame, bg='white')
        button_frame.pack(fill='x', padx=20, pady=20)
        
        payment_btn = tk.Button(
            button_frame,
            text="Process Payment",
            command=self.process_payment,
            font=("Helvetica", 12, "bold"),
            bg='#27ae60',
            fg='white',
            padx=20,
            pady=10
        )
        payment_btn.pack()
        
        # Load bills for payment
        self.load_payment_bills()
    
    def on_patient_select(self, event=None):
        """When patient is selected"""
        pass
    
    def on_bill_type_change(self):
        """Update form based on bill type"""
        # Clear special charges
        for widget in self.special_charges_frame.winfo_children():
            widget.destroy()
        
        bill_type = self.bill_type.get()
        
        if bill_type == "IPD":
            # Room charges
            room_frame = tk.Frame(self.special_charges_frame, bg='white')
            room_frame.pack(fill='x', pady=5)
            
            tk.Label(room_frame, text="Room Charges per Day:", font=("Helvetica", 11), 
                    bg='white', fg='#2c3e50').pack(side='left')
            self.room_charges_entry = tk.Entry(room_frame, font=("Helvetica", 11), width=20)
            self.room_charges_entry.insert(0, "2000")
            self.room_charges_entry.pack(side='left', padx=10)
            
            tk.Label(room_frame, text="Stay Days:", font=("Helvetica", 11), 
                    bg='white', fg='#2c3e50').pack(side='left')
            self.stay_days_entry = tk.Entry(room_frame, font=("Helvetica", 11), width=10)
            self.stay_days_entry.insert(0, "5")
            self.stay_days_entry.pack(side='left', padx=10)
            
            add_room_btn = tk.Button(
                room_frame,
                text="Add Room Charges",
                command=self.add_room_charges,
                font=("Helvetica", 10, "bold"),
                bg='#3498db',
                fg='white'
            )
            add_room_btn.pack(side='left', padx=10)
    
    def add_bill_item(self):
        """Add item to bill"""
        description = self.desc_entry.get().strip()
        amount = self.amount_entry.get().strip()
        quantity = self.quantity_entry.get().strip()
        
        if not all([description, amount, quantity]):
            messagebox.showerror("Error", "Please fill all item fields")
            return
        
        if not Validators.validate_amount(amount):
            messagebox.showerror("Error", "Invalid amount")
            return
        
        try:
            amount_float = float(amount)
            quantity_int = int(quantity)
            
            if amount_float <= 0 or quantity_int <= 0:
                messagebox.showerror("Error", "Amount and quantity must be positive")
                return
            
            # Add to items list
            self.bill_items.append({
                'description': description,
                'amount': amount_float,
                'quantity': quantity_int
            })
            
            # Update display
            self.update_bill_items_display()
            
            # Clear form
            self.desc_entry.delete(0, tk.END)
            self.amount_entry.delete(0, tk.END)
            self.quantity_entry.delete(0, tk.END)
            self.quantity_entry.insert(0, "1")
            
        except ValueError:
            messagebox.showerror("Error", "Invalid amount or quantity format")
    
    def add_room_charges(self):
        """Add room charges for IPD bill"""
        if self.bill_type.get() != "IPD":
            return
        
        charges = self.room_charges_entry.get().strip()
        days = self.stay_days_entry.get().strip()
        
        if not all([charges, days]):
            messagebox.showerror("Error", "Please fill room charges and days")
            return
        
        if not Validators.validate_amount(charges):
            messagebox.showerror("Error", "Invalid room charges")
            return
        
        try:
            charges_float = float(charges)
            days_int = int(days)
            
            if charges_float <= 0 or days_int <= 0:
                messagebox.showerror("Error", "Charges and days must be positive")
                return
            
            # Add room charges as item
            self.bill_items.append({
                'description': f"Room Charges ({days_int} days)",
                'amount': charges_float * days_int,
                'quantity': 1
            })
            
            # Update display
            self.update_bill_items_display()
            
        except ValueError:
            messagebox.showerror("Error", "Invalid charges or days format")
    
    def update_bill_items_display(self):
        """Update the bill items display"""
        # Clear current display
        for widget in self.items_list_frame.winfo_children():
            widget.destroy()
        
        # Add items
        total_amount = 0
        for i, item in enumerate(self.bill_items):
            item_frame = tk.Frame(self.items_list_frame, bg='white')
            item_frame.pack(fill='x', pady=2)
            
            desc_label = tk.Label(item_frame, text=item['description'], 
                                font=("Helvetica", 10), bg='white', width=20)
            desc_label.grid(row=0, column=0, padx=2)
            
            amount_label = tk.Label(item_frame, text=f"₹{item['amount']:.2f}", 
                                  font=("Helvetica", 10), bg='white', width=15)
            amount_label.grid(row=0, column=1, padx=2)
            
            qty_label = tk.Label(item_frame, text=str(item['quantity']), 
                               font=("Helvetica", 10), bg='white', width=10)
            qty_label.grid(row=0, column=2, padx=2)
            
            item_total = item['amount'] * item['quantity']
            total_amount += item_total
            
            remove_btn = tk.Button(
                item_frame,
                text="Remove",
                command=lambda idx=i: self.remove_bill_item(idx),
                font=("Helvetica", 8),
                bg='#e74c3c',
                fg='white'
            )
            remove_btn.grid(row=0, column=3, padx=2)
        
        # Update summary
        tax = total_amount * 0.18  # 18% tax
        grand_total = total_amount + tax
        
        self.summary_label.config(
            text=f"Subtotal: ₹{total_amount:,.2f}\nTax (18%): ₹{tax:,.2f}\nGrand Total: ₹{grand_total:,.2f}"
        )
    
    def remove_bill_item(self, index):
        """Remove item from bill"""
        if 0 <= index < len(self.bill_items):
            self.bill_items.pop(index)
            self.update_bill_items_display()
    
    def create_bill(self):
        """Create the bill"""
        if not self.bill_items:
            messagebox.showerror("Error", "Please add at least one bill item")
            return
        
        patient_str = self.patient_var.get()
        if not patient_str:
            messagebox.showerror("Error", "Please select a patient")
            return
        
        # Extract patient ID
        patient_id = patient_str.split(' - ')[0]
        patient = self.hospital.get_patient_by_id(patient_id)
        
        if not patient:
            messagebox.showerror("Error", "Patient not found")
            return
        
        try:
            # Create bill based on type
            bill_type = self.bill_type.get()
            if bill_type == "OPD":
                bill = self.hospital.create_bill(patient_id, "OPD", consultation_fee=500)
            elif bill_type == "IPD":
                bill = self.hospital.create_bill(patient_id, "IPD", room_charges=2000, stay_days=5)
            elif bill_type == "Emergency":
                bill = self.hospital.create_bill(patient_id, "Emergency", emergency_fee=1000)
            else:
                bill = self.hospital.create_bill(patient_id, "General")
            
            # Add items to bill
            for item in self.bill_items:
                bill.add_item(item['description'], item['amount'], item['quantity'])
            
            # Save to database
            bill_data = bill.to_dict()
            bill_data['bill_type'] = bill_type
            self.hospital.db_manager.save_bill(bill_data)
            
            messagebox.showinfo("Success", 
                              f"Bill created successfully!\n"
                              f"Bill ID: {bill.bill_id}\n"
                              f"Total Amount: ₹{bill.total_amount:,.2f}")
            
            # Reset form
            self.bill_items = []
            self.update_bill_items_display()
            self.patient_var.set("")
            self.load_bills()
            self.load_payment_bills()
            
        except Exception as e:
            messagebox.showerror("Error", f"Failed to create bill: {str(e)}")
    
    def load_bills(self):
        """Load bills into the treeview"""
        # Clear existing items
        for item in self.bills_tree.get_children():
            self.bills_tree.delete(item)
        
        # Get all bills from database
        bills_data = self.hospital.db_manager.load_all_bills()
        
        # Filter by status
        filter_status = self.bill_filter.get()
        if filter_status != "All":
            bills_data = [b for b in bills_data if b['status'] == filter_status]
        
        # Add bills to treeview
        for bill in bills_data:
            patient = self.hospital.get_patient_by_id(bill['patient_id'])
            patient_name = patient.name if patient else "Unknown"
            
            self.bills_tree.insert('', 'end', values=(
                bill['bill_id'],
                patient_name,
                bill.get('bill_type', 'General'),
                f"₹{bill['total_amount']:,.2f}",
                f"₹{bill['paid_amount']:,.2f}",
                f"₹{bill['total_amount'] - bill['paid_amount']:,.2f}",
                bill['status']
            ))
    
    def load_payment_bills(self):
        """Load bills for payment processing"""
        bills_data = self.hospital.db_manager.load_all_bills()
        
        # Filter bills with balance
        pending_bills = [b for b in bills_data if b['status'] != 'Paid']
        
        bill_options = []
        for bill in pending_bills:
            patient = self.hospital.get_patient_by_id(bill['patient_id'])
            patient_name = patient.name if patient else "Unknown"
            balance = bill['total_amount'] - bill['paid_amount']
            bill_options.append(f"{bill['bill_id']} - {patient_name} (Balance: ₹{balance:,.2f})")
        
        self.payment_bill_combo['values'] = bill_options
        if bill_options:
            self.payment_bill_combo.set(bill_options[0])
            self.on_payment_bill_select()
    
    def on_payment_bill_select(self, event=None):
        """When payment bill is selected"""
        bill_str = self.payment_bill_var.get()
        if not bill_str:
            return
        
        # Extract bill ID
        bill_id = bill_str.split(' - ')[0]
        
        # Find bill data
        bills_data = self.hospital.db_manager.load_all_bills()
        bill_data = next((b for b in bills_data if b['bill_id'] == bill_id), None)
        
        if not bill_data:
            return
        
        # Display bill details
        patient = self.hospital.get_patient_by_id(bill_data['patient_id'])
        patient_name = patient.name if patient else "Unknown"
        
        details = f"Bill ID: {bill_data['bill_id']}\n"
        details += f"Patient: {patient_name}\n"
        details += f"Total Amount: ₹{bill_data['total_amount']:,.2f}\n"
        details += f"Paid Amount: ₹{bill_data['paid_amount']:,.2f}\n"
        details += f"Balance: ₹{bill_data['total_amount'] - bill_data['paid_amount']:,.2f}\n"
        details += f"Status: {bill_data['status']}\n\n"
        details += "Items:\n"
        
        for item in bill_data['items']:
            details += f"  • {item['description']}: ₹{item['total']:,.2f}\n"
        
        self.bill_details_text.delete(1.0, tk.END)
        self.bill_details_text.insert(tk.END, details)
        
        # Set payment amount to balance
        balance = bill_data['total_amount'] - bill_data['paid_amount']
        self.payment_amount_entry.delete(0, tk.END)
        self.payment_amount_entry.insert(0, str(balance))
    
    def process_payment(self):
        """Process payment for selected bill"""
        bill_str = self.payment_bill_var.get()
        amount_str = self.payment_amount_entry.get().strip()
        method = self.payment_method.get()
        
        if not bill_str:
            messagebox.showerror("Error", "Please select a bill")
            return
        
        if not amount_str:
            messagebox.showerror("Error", "Please enter payment amount")
            return
        
        if not Validators.validate_amount(amount_str):
            messagebox.showerror("Error", "Invalid payment amount")
            return
        
        try:
            amount = float(amount_str)
            if amount <= 0:
                messagebox.showerror("Error", "Payment amount must be positive")
                return
            
            # Extract bill ID
            bill_id = bill_str.split(' - ')[0]
            
            # Find bill
            bills_data = self.hospital.db_manager.load_all_bills()
            bill_data = next((b for b in bills_data if b['bill_id'] == bill_id), None)
            
            if not bill_data:
                messagebox.showerror("Error", "Bill not found")
                return
            
            # Update bill with payment
            bill_data['paid_amount'] += amount
            if bill_data['paid_amount'] >= bill_data['total_amount']:
                bill_data['status'] = 'Paid'
            elif bill_data['paid_amount'] > 0:
                bill_data['status'] = 'Partially Paid'
            
            # Save updated bill
            self.hospital.db_manager.save_bill(bill_data)
            
            messagebox.showinfo("Success", 
                              f"Payment processed successfully!\n"
                              f"Amount: ₹{amount:,.2f}\n"
                              f"Method: {method}\n"
                              f"New Balance: ₹{bill_data['total_amount'] - bill_data['paid_amount']:,.2f}")
            
            # Refresh displays
            self.load_bills()
            self.load_payment_bills()
            self.payment_amount_entry.delete(0, tk.END)
            
        except Exception as e:
            messagebox.showerror("Error", f"Payment failed: {str(e)}")