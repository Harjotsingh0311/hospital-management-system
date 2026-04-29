import sqlite3
import json
from datetime import datetime
from typing import List, Dict, Any
import os

class DatabaseManager:
    """Database Management Class - Singleton Pattern"""
    
    _instance = None
    
    def __new__(cls):
        if cls._instance is None:
            cls._instance = super(DatabaseManager, cls).__new__(cls)
            cls._instance._initialized = False
        return cls._instance
    
    def __init__(self):
        if not self._initialized:
            # Create data directory first
            os.makedirs("data", exist_ok=True)
            self.db_path = "data/hospital_data.db"
            self._create_tables()
            self._initialized = True
    
    def _create_tables(self):
        """Create all necessary tables"""
        try:
            print("🔄 Creating database tables...")
            
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            
            # Patients table
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS patients (
                    patient_id TEXT PRIMARY KEY,
                    name TEXT NOT NULL,
                    age INTEGER NOT NULL,
                    contact TEXT,
                    address TEXT,
                    patient_type TEXT NOT NULL,
                    admission_date TEXT,
                    room_number TEXT,
                    emergency_type TEXT,
                    is_active BOOLEAN DEFAULT TRUE,
                    assigned_doctor_id TEXT,
                    registration_date TEXT
                )
            ''')
            
            # Staff table
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS staff (
                    staff_id TEXT PRIMARY KEY,
                    name TEXT NOT NULL,
                    age INTEGER NOT NULL,
                    contact TEXT,
                    address TEXT,
                    role TEXT NOT NULL,
                    department TEXT,
                    specialization TEXT,
                    license_number TEXT,
                    salary REAL,
                    is_available BOOLEAN DEFAULT TRUE,
                    registration_date TEXT
                )
            ''')
            
            # Appointments table
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS appointments (
                    appointment_id TEXT PRIMARY KEY,
                    patient_id TEXT,
                    doctor_id TEXT,
                    appointment_date TEXT,
                    reason TEXT,
                    status TEXT,
                    notes TEXT,
                    created_at TEXT,
                    FOREIGN KEY (patient_id) REFERENCES patients (patient_id),
                    FOREIGN KEY (doctor_id) REFERENCES staff (staff_id)
                )
            ''')
            
            # Medical records table
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS medical_records (
                    record_id TEXT PRIMARY KEY,
                    patient_id TEXT,
                    doctor_id TEXT,
                    diagnosis TEXT,
                    symptoms TEXT,
                    treatments TEXT,
                    prescriptions TEXT,
                    test_results TEXT,
                    vital_signs TEXT,
                    creation_date TEXT,
                    FOREIGN KEY (patient_id) REFERENCES patients (patient_id),
                    FOREIGN KEY (doctor_id) REFERENCES staff (staff_id)
                )
            ''')
            
            # Bills table
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS bills (
                    bill_id TEXT PRIMARY KEY,
                    patient_id TEXT,
                    bill_date TEXT,
                    items TEXT,
                    total_amount REAL,
                    paid_amount REAL,
                    status TEXT,
                    bill_type TEXT,
                    FOREIGN KEY (patient_id) REFERENCES patients (patient_id)
                )
            ''')
            
            conn.commit()
            conn.close()
            print("✅ Database tables created successfully!")
            
        except Exception as e:
            print(f"❌ Error creating database tables: {e}")
    
    def save_patient(self, patient_data: Dict[str, Any]):
        """Save patient to database"""
        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            
            cursor.execute('''
                INSERT OR REPLACE INTO patients 
                (patient_id, name, age, contact, address, patient_type, admission_date, 
                 room_number, emergency_type, is_active, assigned_doctor_id, registration_date)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            ''', (
                patient_data['patient_id'],
                patient_data['name'],
                patient_data['age'],
                patient_data['contact'],
                patient_data['address'],
                patient_data['patient_type'],
                patient_data.get('admission_date'),
                patient_data.get('room_number'),
                patient_data.get('emergency_type'),
                patient_data.get('is_active', True),
                patient_data.get('assigned_doctor_id'),
                patient_data.get('registration_date')
            ))
            
            conn.commit()
            conn.close()
            return True
        except Exception as e:
            print(f"❌ Error saving patient: {e}")
            return False
    
    def save_staff(self, staff_data: Dict[str, Any]):
        """Save staff member to database"""
        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            
            cursor.execute('''
                INSERT OR REPLACE INTO staff 
                (staff_id, name, age, contact, address, role, department, 
                 specialization, license_number, salary, is_available, registration_date)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            ''', (
                staff_data['staff_id'],
                staff_data['name'],
                staff_data['age'],
                staff_data['contact'],
                staff_data['address'],
                staff_data['role'],
                staff_data.get('department'),
                staff_data.get('specialization'),
                staff_data.get('license_number'),
                staff_data.get('salary', 0),
                staff_data.get('is_available', True),
                staff_data.get('registration_date')
            ))
            
            conn.commit()
            conn.close()
            return True
        except Exception as e:
            print(f"❌ Error saving staff: {e}")
            return False
    
    def save_appointment(self, appointment_data: Dict[str, Any]):
        """Save appointment to database"""
        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            
            cursor.execute('''
                INSERT OR REPLACE INTO appointments 
                (appointment_id, patient_id, doctor_id, appointment_date, reason, status, notes, created_at)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?)
            ''', (
                appointment_data['appointment_id'],
                appointment_data['patient_id'],
                appointment_data['doctor_id'],
                appointment_data['appointment_date'],
                appointment_data.get('reason', ''),
                appointment_data['status'],
                appointment_data.get('notes', ''),
                appointment_data.get('created_at')
            ))
            
            conn.commit()
            conn.close()
            return True
        except Exception as e:
            print(f"❌ Error saving appointment: {e}")
            return False
    
    def save_medical_record(self, record_data: Dict[str, Any]):
        """Save medical record to database"""
        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            
            cursor.execute('''
                INSERT OR REPLACE INTO medical_records 
                (record_id, patient_id, doctor_id, diagnosis, symptoms, treatments, 
                 prescriptions, test_results, vital_signs, creation_date)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            ''', (
                record_data['record_id'],
                record_data['patient_id'],
                record_data['doctor_id'],
                record_data.get('diagnosis', ''),
                json.dumps(record_data.get('symptoms', [])),
                json.dumps(record_data.get('treatments', [])),
                json.dumps(record_data.get('prescriptions', [])),
                json.dumps(record_data.get('test_results', [])),
                json.dumps(record_data.get('vital_signs', {})),
                record_data.get('creation_date')
            ))
            
            conn.commit()
            conn.close()
            return True
        except Exception as e:
            print(f"❌ Error saving medical record: {e}")
            return False
    
    def save_bill(self, bill_data: Dict[str, Any]):
        """Save bill to database"""
        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            
            cursor.execute('''
                INSERT OR REPLACE INTO bills 
                (bill_id, patient_id, bill_date, items, total_amount, paid_amount, status, bill_type)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?)
            ''', (
                bill_data['bill_id'],
                bill_data['patient_id'],
                bill_data['bill_date'],
                json.dumps(bill_data.get('items', [])),
                bill_data['total_amount'],
                bill_data['paid_amount'],
                bill_data['status'],
                bill_data.get('bill_type', 'General')
            ))
            
            conn.commit()
            conn.close()
            return True
        except Exception as e:
            print(f"❌ Error saving bill: {e}")
            return False
    
    def load_all_patients(self) -> List[Dict[str, Any]]:
        """Load all patients from database"""
        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            
            cursor.execute('SELECT * FROM patients')
            patients = cursor.fetchall()
            
            conn.close()
            
            # Convert to list of dictionaries
            columns = ['patient_id', 'name', 'age', 'contact', 'address', 'patient_type', 
                      'admission_date', 'room_number', 'emergency_type', 'is_active', 
                      'assigned_doctor_id', 'registration_date']
            
            return [dict(zip(columns, patient)) for patient in patients]
        except Exception as e:
            print(f"❌ Error loading patients: {e}")
            return []
    
    def load_all_staff(self) -> List[Dict[str, Any]]:
        """Load all staff from database"""
        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            
            cursor.execute('SELECT * FROM staff')
            staff = cursor.fetchall()
            
            conn.close()
            
            columns = ['staff_id', 'name', 'age', 'contact', 'address', 'role', 'department',
                      'specialization', 'license_number', 'salary', 'is_available', 'registration_date']
            
            return [dict(zip(columns, staff_member)) for staff_member in staff]
        except Exception as e:
            print(f"❌ Error loading staff: {e}")
            return []
    
    def load_all_appointments(self) -> List[Dict[str, Any]]:
        """Load all appointments from database"""
        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            
            cursor.execute('SELECT * FROM appointments')
            appointments = cursor.fetchall()
            
            conn.close()
            
            columns = ['appointment_id', 'patient_id', 'doctor_id', 'appointment_date', 
                      'reason', 'status', 'notes', 'created_at']
            
            return [dict(zip(columns, appointment)) for appointment in appointments]
        except Exception as e:
            print(f"❌ Error loading appointments: {e}")
            return []
    
    def load_all_bills(self) -> List[Dict[str, Any]]:
        """Load all bills from database"""
        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            
            cursor.execute('SELECT * FROM bills')
            bills = cursor.fetchall()
            
            conn.close()
            
            columns = ['bill_id', 'patient_id', 'bill_date', 'items', 'total_amount', 
                      'paid_amount', 'status', 'bill_type']
            
            result = []
            for bill in bills:
                bill_dict = dict(zip(columns, bill))
                # Parse JSON fields
                bill_dict['items'] = json.loads(bill_dict['items']) if bill_dict['items'] else []
                result.append(bill_dict)
            
            return result
        except Exception as e:
            print(f"❌ Error loading bills: {e}")
            return []