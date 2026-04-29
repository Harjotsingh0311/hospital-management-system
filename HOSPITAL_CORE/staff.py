from .person import Person
from enum import Enum
import uuid

class Department(Enum):
    CARDIOLOGY = "Cardiology"
    NEUROLOGY = "Neurology"
    ORTHOPEDICS = "Orthopedics"
    PEDIATRICS = "Pediatrics"
    EMERGENCY = "Emergency"
    GENERAL = "General Medicine"

class Specialization(Enum):
    CARDIOLOGIST = "Cardiologist"
    NEUROLOGIST = "Neurologist"
    ORTHOPEDIC = "Orthopedic Surgeon"
    PEDIATRICIAN = "Pediatrician"
    EMERGENCY_PHYSICIAN = "Emergency Physician"
    GENERAL_PRACTITIONER = "General Practitioner"

class Staff(Person):
    """Base Staff Class"""
    
    def __init__(self, name: str, age: int, contact: str, address: str, department: Department):
        super().__init__(name, age, contact, address)
        self._staff_id = f"STAFF{self._id}"
        self._department = department
        self._salary = 0.0
        self._is_available = True
    
    @property
    def staff_id(self) -> str:
        return self._staff_id
    
    @property
    def department(self) -> Department:
        return self._department
    
    @property
    def salary(self) -> float:
        return self._salary
    
    @salary.setter
    def salary(self, value: float):
        self._salary = value
    
    @property
    def is_available(self) -> bool:
        return self._is_available
    
    @is_available.setter
    def is_available(self, value: bool):
        self._is_available = value

class Doctor(Staff):
    """Doctor Class with Specialization"""
    
    def __init__(self, name: str, age: int, contact: str, address: str, 
                 department: Department, specialization: Specialization, license_number: str):
        super().__init__(name, age, contact, address, department)
        self._doctor_id = f"DOC{self._id}"
        self._specialization = specialization
        self._license_number = license_number
        self._patients_assigned = []
        self._qualifications = []
    
    def get_role(self) -> str:
        return "Doctor"
    
    @property
    def doctor_id(self) -> str:
        return self._doctor_id
    
    @property
    def specialization(self) -> Specialization:
        return self._specialization
    
    @property
    def license_number(self) -> str:
        return self._license_number
    
    def add_qualification(self, qualification: str):
        self._qualifications.append(qualification)
    
    def assign_patient(self, patient):
        self._patients_assigned.append(patient)
        patient.assigned_doctor = self
    
    def remove_patient(self, patient):
        if patient in self._patients_assigned:
            self._patients_assigned.remove(patient)
    
    def get_assigned_patients(self):
        return self._patients_assigned
    
    def can_treat_patient(self, patient) -> bool:
        """Check if doctor can treat patient based on specialization and patient age"""
        if patient.get_age_category() == "Pediatric" and self._specialization != Specialization.PEDIATRICIAN:
            return False
        return True

class Nurse(Staff):
    """Nurse Class"""
    
    def __init__(self, name: str, age: int, contact: str, address: str, 
                 department: Department, license_number: str):
        super().__init__(name, age, contact, address, department)
        self._nurse_id = f"NUR{self._id}"
        self._license_number = license_number
        self._shift = "Day"  # Day, Night, Rotating
        self._patients_assigned = []
    
    def get_role(self) -> str:
        return "Nurse"
    
    @property
    def nurse_id(self) -> str:
        return self._nurse_id
    
    @property
    def shift(self) -> str:
        return self._shift
    
    @shift.setter
    def shift(self, value: str):
        self._shift = value
    
    def assign_patient(self, patient):
        self._patients_assigned.append(patient)
    
    def get_assigned_patients(self):
        return self._patients_assigned

class Receptionist(Staff):
    """Receptionist Class"""
    
    def __init__(self, name: str, age: int, contact: str, address: str, department: Department):
        super().__init__(name, age, contact, address, department)
        self._receptionist_id = f"REC{self._id}"
        self._shift = "Day"
    
    def get_role(self) -> str:
        return "Receptionist"
    
    @property
    def receptionist_id(self) -> str:
        return self._receptionist_id
    
    def register_patient(self, patient_data: dict):
        """Register new patient - polymorphism in action"""
        # This method will be implemented in coordination with Hospital class
        pass

class Admin(Staff):
    """Administrator Class"""
    
    def __init__(self, name: str, age: int, contact: str, address: str):
        super().__init__(name, age, contact, address, Department.GENERAL)
        self._admin_id = f"ADM{self._id}"
        self._access_level = "Full"
    
    def get_role(self) -> str:
        return "Administrator"
    
    @property
    def admin_id(self) -> str:
        return self._admin_id
    
    def generate_reports(self):
        """Generate system reports"""
        pass
    
    def manage_users(self):
        """Manage system users"""
        pass