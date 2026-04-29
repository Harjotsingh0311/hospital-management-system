from .patient import Patient, OPDPatient, IPDPatient, EmergencyPatient, PatientType
from .staff import Doctor, Nurse, Receptionist, Admin, Department, Specialization
from .medical import MedicalRecord, Appointment, AppointmentStatus, TreatmentType
from .billing import Bill, OPBill, IPDBill, EmergencyBill
from .database import DatabaseManager
from datetime import datetime
from typing import List, Dict, Any

class Hospital:
    """Main Hospital Controller Class - Singleton Pattern"""
    
    _instance = None
    
    def __new__(cls):
        if cls._instance is None:
            cls._instance = super(Hospital, cls).__new__(cls)
            cls._instance._initialized = False
        return cls._instance
    
    def __init__(self):
        if not self._initialized:
            self.db_manager = DatabaseManager()
            self._patients = []
            self._staff = []
            self._appointments = []
            self._medical_records = []
            self._bills = []
            self._load_initial_data()
            self._initialized = True
    
    def _load_initial_data(self):
        """Load initial data from database and create sample data if empty"""
        # Load from database
        self._load_patients_from_db()
        self._load_staff_from_db()
        self._load_appointments_from_db()
        self._load_bills_from_db()
        
        # If no data exists, create sample data
        if not self._staff:
            self._create_sample_staff()
        if not self._patients:
            self._create_sample_patients()
    
    def _load_patients_from_db(self):
        """Load patients from database"""
        patient_data = self.db_manager.load_all_patients()
        for data in patient_data:
            try:
                if data['patient_type'] == 'OPD':
                    patient = OPDPatient(
                        data['name'], 
                        data['age'], 
                        data['contact'], 
                        data['address']
                    )
                elif data['patient_type'] == 'IPD':
                    patient = IPDPatient(
                        data['name'], 
                        data['age'], 
                        data['contact'], 
                        data['address'],
                        data.get('room_number', '101')
                    )
                elif data['patient_type'] == 'Emergency':
                    patient = EmergencyPatient(
                        data['name'], 
                        data['age'], 
                        data['contact'], 
                        data['address'],
                        data.get('emergency_type', 'General')
                    )
                else:
                    continue
                
                # Set additional properties
                patient._patient_id = data['patient_id']
                if not data.get('is_active', True):
                    patient.discharge()
                
                self._patients.append(patient)
            except Exception as e:
                print(f"Error loading patient {data['patient_id']}: {e}")
    
    def _load_staff_from_db(self):
        """Load staff from database"""
        staff_data = self.db_manager.load_all_staff()
        for data in staff_data:
            try:
                if data['role'] == 'Doctor':
                    staff_member = Doctor(
                        data['name'],
                        data['age'],
                        data['contact'],
                        data['address'],
                        Department(data['department']),
                        Specialization(data['specialization']),
                        data['license_number']
                    )
                elif data['role'] == 'Nurse':
                    staff_member = Nurse(
                        data['name'],
                        data['age'],
                        data['contact'],
                        data['address'],
                        Department(data['department']),
                        data['license_number']
                    )
                elif data['role'] == 'Receptionist':
                    staff_member = Receptionist(
                        data['name'],
                        data['age'],
                        data['contact'],
                        data['address'],
                        Department(data['department'])
                    )
                elif data['role'] == 'Administrator':
                    staff_member = Admin(
                        data['name'],
                        data['age'],
                        data['contact'],
                        data['address']
                    )
                else:
                    continue
                
                staff_member._staff_id = data['staff_id']
                staff_member.salary = data.get('salary', 0)
                staff_member.is_available = data.get('is_available', True)
                
                self._staff.append(staff_member)
            except Exception as e:
                print(f"Error loading staff {data['staff_id']}: {e}")
    
    def _load_appointments_from_db(self):
        """Load appointments from database"""
        appointment_data = self.db_manager.load_all_appointments()
        for data in appointment_data:
            try:
                patient = self.get_patient_by_id(data['patient_id'])
                doctor = self.get_staff_by_id(data['doctor_id'])
                
                if patient and doctor:
                    appointment = Appointment(
                        patient,
                        doctor,
                        datetime.fromisoformat(data['appointment_date']),
                        data.get('reason', '')
                    )
                    appointment._appointment_id = data['appointment_id']
                    
                    # Set status
                    status_map = {
                        'Scheduled': AppointmentStatus.SCHEDULED,
                        'Completed': AppointmentStatus.COMPLETED,
                        'Cancelled': AppointmentStatus.CANCELLED,
                        'In Progress': AppointmentStatus.IN_PROGRESS
                    }
                    appointment._status = status_map.get(data['status'], AppointmentStatus.SCHEDULED)
                    
                    self._appointments.append(appointment)
            except Exception as e:
                print(f"Error loading appointment {data['appointment_id']}: {e}")
    
    def _load_bills_from_db(self):
        """Load bills from database"""
        bill_data = self.db_manager.load_all_bills()
        for data in bill_data:
            try:
                patient = self.get_patient_by_id(data['patient_id'])
                if patient:
                    if data['bill_type'] == 'OPD':
                        bill = OPBill(patient)  # CORRECTED
                    elif data['bill_type'] == 'IPD':
                        bill = IPDBill(patient, 1000, 5)  # Default values
                    elif data['bill_type'] == 'Emergency':
                        bill = EmergencyBill(patient)
                    else:
                        bill = Bill(patient)
                    
                    bill._bill_id = data['bill_id']
                    bill._items = data['items']
                    bill._total_amount = data['total_amount']
                    bill._paid_amount = data['paid_amount']
                    bill._status = data['status']
                    
                    self._bills.append(bill)
            except Exception as e:
                print(f"Error loading bill {data['bill_id']}: {e}")
    
    def _create_sample_staff(self):
        """Create sample staff members for demonstration"""
        sample_doctors = [
            ("Dr. Rajesh Kumar", 45, "9876543210", "Delhi", Department.CARDIOLOGY, Specialization.CARDIOLOGIST, "MC/1234/05"),
            ("Dr. Priya Sharma", 38, "9876543211", "Mumbai", Department.NEUROLOGY, Specialization.NEUROLOGIST, "MC/2345/06"),
            ("Dr. Amit Patel", 42, "9876543212", "Bangalore", Department.ORTHOPEDICS, Specialization.ORTHOPEDIC, "MC/3456/07"),
            ("Dr. Sunita Singh", 35, "9876543213", "Chennai", Department.PEDIATRICS, Specialization.PEDIATRICIAN, "MC/4567/08"),
            ("Dr. Rohan Verma", 40, "9876543214", "Kolkata", Department.EMERGENCY, Specialization.EMERGENCY_PHYSICIAN, "MC/5678/09")
        ]
        
        for name, age, contact, address, dept, spec, license_no in sample_doctors:
            doctor = Doctor(name, age, contact, address, dept, spec, license_no)
            doctor.salary = 80000 + (age - 30) * 5000
            self.add_staff(doctor)
        
        # Sample nurses
        sample_nurses = [
            ("Anita Desai", 32, "9876543220", "Delhi", Department.CARDIOLOGY, "NR/1001/15"),
            ("Bina Joshi", 28, "9876543221", "Mumbai", Department.EMERGENCY, "NR/1002/16"),
            ("Chitra Nair", 35, "9876543222", "Bangalore", Department.PEDIATRICS, "NR/1003/17")
        ]
        
        for name, age, contact, address, dept, license_no in sample_nurses:
            nurse = Nurse(name, age, contact, address, dept, license_no)
            nurse.salary = 40000
            self.add_staff(nurse)
        
        # Sample receptionist and admin
        receptionist = Receptionist("Rahul Mehta", 29, "9876543230", "Delhi", Department.GENERAL)
        receptionist.salary = 35000
        self.add_staff(receptionist)
        
        admin = Admin("Admin User", 40, "9876543240", "Hospital Admin")
        admin.salary = 60000
        self.add_staff(admin)
    
    def _create_sample_patients(self):
        """Create sample patients for demonstration"""
        sample_patients = [
            ("John Mathew", 65, "9876543250", "Delhi", PatientType.IPD, "201"),
            ("Meera Reddy", 28, "9876543251", "Mumbai", PatientType.OPD, None),
            ("Vikram Joshi", 45, "9876543252", "Bangalore", PatientType.EMERGENCY, None),
            ("Anjali Patil", 8, "9876543253", "Chennai", PatientType.IPD, "105"),
            ("Sanjay Malhotra", 72, "9876543254", "Kolkata", PatientType.OPD, None)
        ]
        
        for name, age, contact, address, p_type, room in sample_patients:
            if p_type == PatientType.IPD:
                patient = IPDPatient(name, age, contact, address, room)
                patient.daily_charges = 2000
            elif p_type == PatientType.OPD:
                patient = OPDPatient(name, age, contact, address)
            else:
                patient = EmergencyPatient(name, age, contact, address, "Accident")
            
            self.add_patient(patient)
    
    # Patient Management Methods
    def add_patient(self, patient: Patient) -> bool:
        """Add a new patient to the system"""
        try:
            self._patients.append(patient)
            # Save to database
            patient_data = {
                'patient_id': patient.patient_id,
                'name': patient.name,
                'age': patient.age,
                'contact': patient.contact,
                'address': patient.address,
                'patient_type': patient.patient_type.value,
                'admission_date': patient._admission_date.isoformat(),
                'is_active': patient.is_active,
                'registration_date': patient._registration_date.isoformat()
            }
            
            if patient.patient_type == PatientType.IPD:
                patient_data['room_number'] = patient.room_number
            elif patient.patient_type == PatientType.EMERGENCY:
                patient_data['emergency_type'] = patient.emergency_type
            
            self.db_manager.save_patient(patient_data)
            return True
        except Exception as e:
            print(f"Error adding patient: {e}")
            return False
    
    def get_patient_by_id(self, patient_id: str) -> Patient:
        """Get patient by ID"""
        for patient in self._patients:
            if patient.patient_id == patient_id:
                return patient
        return None
    
    def get_patients_by_type(self, patient_type: PatientType) -> List[Patient]:
        """Get patients by type"""
        return [p for p in self._patients if p.patient_type == patient_type and p.is_active]
    
    def discharge_patient(self, patient_id: str) -> bool:
        """Discharge a patient"""
        patient = self.get_patient_by_id(patient_id)
        if patient:
            patient.discharge()
            # Update in database
            self.db_manager.save_patient({
                'patient_id': patient.patient_id,
                'name': patient.name,
                'age': patient.age,
                'contact': patient.contact,
                'address': patient.address,
                'patient_type': patient.patient_type.value,
                'is_active': False
            })
            return True
        return False
    
    # Staff Management Methods
    def add_staff(self, staff_member) -> bool:
        """Add a new staff member to the system"""
        try:
            self._staff.append(staff_member)
            # Save to database
            staff_data = {
                'staff_id': staff_member.staff_id,
                'name': staff_member.name,
                'age': staff_member.age,
                'contact': staff_member.contact,
                'address': staff_member.address,
                'role': staff_member.get_role(),
                'salary': staff_member.salary,
                'is_available': staff_member.is_available,
                'registration_date': staff_member._registration_date.isoformat()
            }
            
            if hasattr(staff_member, 'department'):
                staff_data['department'] = staff_member.department.value
            
            if hasattr(staff_member, 'specialization'):
                staff_data['specialization'] = staff_member.specialization.value
            
            if hasattr(staff_member, 'license_number'):
                staff_data['license_number'] = staff_member.license_number
            
            self.db_manager.save_staff(staff_data)
            return True
        except Exception as e:
            print(f"Error adding staff: {e}")
            return False
    
    def get_staff_by_id(self, staff_id: str):
        """Get staff member by ID"""
        for staff in self._staff:
            if staff.staff_id == staff_id:
                return staff
        return None
    
    def get_staff_by_role(self, role: str) -> List:
        """Get staff members by role"""
        return [s for s in self._staff if s.get_role() == role and s.is_available]
    
    def get_doctors_by_department(self, department: Department) -> List[Doctor]:
        """Get doctors by department"""
        return [d for d in self._staff if isinstance(d, Doctor) and d.department == department and d.is_available]
    
    # Appointment Management Methods
    def schedule_appointment(self, patient_id: str, doctor_id: str, 
                           appointment_date: datetime, reason: str = "") -> Appointment:
        """Schedule a new appointment"""
        patient = self.get_patient_by_id(patient_id)
        doctor = self.get_staff_by_id(doctor_id)
        
        if patient and doctor:
            appointment = Appointment(patient, doctor, appointment_date, reason)
            self._appointments.append(appointment)
            
            # Save to database
            self.db_manager.save_appointment(appointment.to_dict())
            return appointment
        
        return None
    
    def get_appointments_by_doctor(self, doctor_id: str) -> List[Appointment]:
        """Get appointments for a specific doctor"""
        return [a for a in self._appointments if a.doctor.staff_id == doctor_id]
    
    def get_appointments_by_patient(self, patient_id: str) -> List[Appointment]:
        """Get appointments for a specific patient"""
        return [a for a in self._appointments if a.patient.patient_id == patient_id]
    
    def get_todays_appointments(self) -> List[Appointment]:
        """Get today's appointments"""
        today = datetime.now().date()
        return [a for a in self._appointments if a.appointment_date.date() == today]
    
    # Medical Records Management
    def create_medical_record(self, patient_id: str, doctor_id: str) -> MedicalRecord:
        """Create a new medical record"""
        patient = self.get_patient_by_id(patient_id)
        doctor = self.get_staff_by_id(doctor_id)
        
        if patient and doctor:
            record = MedicalRecord(patient, doctor)
            self._medical_records.append(record)
            return record
        return None
    
    def get_medical_records_by_patient(self, patient_id: str) -> List[MedicalRecord]:
        """Get medical records for a patient"""
        return [r for r in self._medical_records if r.patient.patient_id == patient_id]
    
    # Billing Management
    def create_bill(self, patient_id: str, bill_type: str, **kwargs) -> Bill:
        """Create a new bill"""
        patient = self.get_patient_by_id(patient_id)
        if not patient:
            return None
        
        if bill_type == "OPD":
            bill = OPBill(patient, kwargs.get('consultation_fee', 500))  # CORRECTED
        elif bill_type == "IPD":
            bill = IPDBill(patient, kwargs.get('room_charges', 2000), kwargs.get('stay_days', 1))
        elif bill_type == "Emergency":
            bill = EmergencyBill(patient, kwargs.get('emergency_fee', 1000))
        else:
            bill = Bill(patient)
        
        self._bills.append(bill)
        return bill
    
    def get_bills_by_patient(self, patient_id: str) -> List[Bill]:
        """Get bills for a patient"""
        return [b for b in self._bills if b.patient.patient_id == patient_id]
    
    # Getters for UI
    @property
    def patients(self) -> List[Patient]:
        return self._patients
    
    @property
    def staff(self) -> List:
        return self._staff
    
    @property
    def appointments(self) -> List[Appointment]:
        return self._appointments
    
    @property
    def doctors(self) -> List[Doctor]:
        return [s for s in self._staff if isinstance(s, Doctor)]
    
    @property
    def active_patients(self) -> List[Patient]:
        return [p for p in self._patients if p.is_active]
    
    def get_statistics(self) -> Dict[str, int]:
        """Get hospital statistics"""
        return {
            'total_patients': len(self._patients),
            'active_patients': len(self.active_patients),
            'total_staff': len(self._staff),
            'doctors_count': len(self.doctors),
            'today_appointments': len(self.get_todays_appointments()),
            'opd_patients': len(self.get_patients_by_type(PatientType.OPD)),
            'ipd_patients': len(self.get_patients_by_type(PatientType.IPD)),
            'emergency_patients': len(self.get_patients_by_type(PatientType.EMERGENCY))
        }