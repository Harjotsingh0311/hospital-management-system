from .person import Person
from datetime import datetime
from enum import Enum
import uuid

class PatientType(Enum):
    OPD = "Outpatient"
    IPD = "Inpatient" 
    EMERGENCY = "Emergency"

class Patient(Person):
    """Base Patient Class"""
    
    def __init__(self, name: str, age: int, contact: str, address: str, patient_type: PatientType):
        super().__init__(name, age, contact, address)
        self._patient_id = f"PAT{self._id}"
        self._patient_type = patient_type
        self._admission_date = datetime.now()
        self._is_active = True
        self._assigned_doctor = None
        self._medical_history = []
    
    def get_role(self) -> str:
        return "Patient"
    
    @property
    def patient_id(self) -> str:
        return self._patient_id
    
    @property
    def patient_type(self) -> PatientType:
        return self._patient_type
    
    @property
    def assigned_doctor(self):
        return self._assigned_doctor
    
    @assigned_doctor.setter
    def assigned_doctor(self, doctor):
        self._assigned_doctor = doctor
    
    def add_medical_record(self, record: str):
        self._medical_history.append({
            'date': datetime.now(),
            'record': record
        })
    
    def get_medical_history(self):
        return self._medical_history
    
    def discharge(self):
        self._is_active = False
    
    @property
    def is_active(self) -> bool:
        return self._is_active
    
    # Polymorphism - different admission procedures
    def admission_procedure(self) -> str:
        return "Standard admission procedure"

class OPDPatient(Patient):
    """Outpatient Department Patient"""
    
    def __init__(self, name: str, age: int, contact: str, address: str):
        super().__init__(name, age, contact, address, PatientType.OPD)
        self._visits = []
        self._next_appointment = None
    
    def add_visit(self, diagnosis: str, treatment: str):
        self._visits.append({
            'date': datetime.now(),
            'diagnosis': diagnosis,
            'treatment': treatment
        })
    
    def schedule_appointment(self, date: datetime):
        self._next_appointment = date
    
    def admission_procedure(self) -> str:
        return "OPD Quick Registration - No bed allocation"
    
    def get_visit_history(self):
        return self._visits

class IPDPatient(Patient):
    """Inpatient Department Patient"""
    
    def __init__(self, name: str, age: int, contact: str, address: str, room_number: str):
        super().__init__(name, age, contact, address, PatientType.IPD)
        self._room_number = room_number
        self._bed_number = None
        self._daily_charges = 0.0
        self._nurse_in_charge = None
    
    @property
    def room_number(self) -> str:
        return self._room_number
    
    @room_number.setter
    def room_number(self, value: str):
        self._room_number = value
    
    @property
    def daily_charges(self) -> float:
        return self._daily_charges
    
    @daily_charges.setter
    def daily_charges(self, value: float):
        self._daily_charges = value
    
    def admission_procedure(self) -> str:
        return "IPD Full Admission - Bed allocated, nurse assigned"
    
    def assign_nurse(self, nurse):
        self._nurse_in_charge = nurse
    
    def calculate_stay_charges(self, days: int) -> float:
        return days * self._daily_charges

class EmergencyPatient(Patient):
    """Emergency Department Patient"""
    
    def __init__(self, name: str, age: int, contact: str, address: str, emergency_type: str):
        super().__init__(name, age, contact, address, PatientType.EMERGENCY)
        self._emergency_type = emergency_type  # Critical, Urgent, Semi-Urgent
        self._triage_level = None
        self._emergency_contact = None
    
    @property
    def emergency_type(self) -> str:
        return self._emergency_type
    
    @property
    def triage_level(self) -> str:
        return self._triage_level
    
    @triage_level.setter
    def triage_level(self, level: str):
        self._triage_level = level
    
    def admission_procedure(self) -> str:
        return "EMERGENCY Immediate Care - Bypass standard procedure"
    
    def set_emergency_contact(self, contact: str):
        self._emergency_contact = contact