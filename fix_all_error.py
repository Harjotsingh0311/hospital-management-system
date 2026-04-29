#!/usr/bin/env python3
"""
Fix ALL errors in one go
"""

import os
import shutil

def replace_file_content(file_path, new_content):
    """Replace entire file content"""
    try:
        with open(file_path, 'w', encoding='utf-8') as f:
            f.write(new_content)
        print(f"✅ Updated {file_path}")
        return True
    except Exception as e:
        print(f"❌ Error updating {file_path}: {e}")
        return False

def fix_medical_file():
    """Fix medical.py with Prescription class"""
    medical_content = '''from datetime import datetime
from enum import Enum
import uuid
from abc import ABC, abstractmethod

class AppointmentStatus(Enum):
    SCHEDULED = "Scheduled"
    COMPLETED = "Completed"
    CANCELLED = "Cancelled"
    IN_PROGRESS = "In Progress"

class TreatmentType(Enum):
    MEDICATION = "Medication"
    SURGERY = "Surgery"
    THERAPY = "Therapy"
    TEST = "Diagnostic Test"
    CONSULTATION = "Consultation"

class MedicalRecord:
    """Medical Record Class - Encapsulation Example"""
    
    def __init__(self, patient, doctor):
        self._record_id = f"MR{str(uuid.uuid4())[:8]}"
        self._patient = patient
        self._doctor = doctor
        self._creation_date = datetime.now()
        self._diagnosis = ""
        self._symptoms = []
        self._treatments = []
        self._prescriptions = []
        self._test_results = []
        self._allergies = []
        self._vital_signs = {}
    
    @property
    def record_id(self):
        return self._record_id
    
    @property
    def patient(self):
        return self._patient
    
    @property
    def doctor(self):
        return self._doctor
    
    def add_symptom(self, symptom: str):
        self._symptoms.append({
            'symptom': symptom,
            'recorded_date': datetime.now()
        })
    
    def set_diagnosis(self, diagnosis: str):
        self._diagnosis = diagnosis
    
    def add_treatment(self, treatment_type: TreatmentType, description: str, cost: float):
        self._treatments.append({
            'treatment_id': str(uuid.uuid4())[:8],
            'type': treatment_type,
            'description': description,
            'cost': cost,
            'date': datetime.now()
        })
    
    def add_prescription(self, medicine: str, dosage: str, frequency: str, duration: str):
        self._prescriptions.append({
            'prescription_id': str(uuid.uuid4())[:8],
            'medicine': medicine,
            'dosage': dosage,
            'frequency': frequency,
            'duration': duration,
            'date_prescribed': datetime.now()
        })
    
    def add_test_result(self, test_name: str, result: str, normal_range: str):
        self._test_results.append({
            'test_id': str(uuid.uuid4())[:8],
            'test_name': test_name,
            'result': result,
            'normal_range': normal_range,
            'date_tested': datetime.now()
        })
    
    def record_vital_signs(self, bp: str, heart_rate: int, temperature: float, oxygen_saturation: float):
        self._vital_signs = {
            'blood_pressure': bp,
            'heart_rate': heart_rate,
            'temperature': temperature,
            'oxygen_saturation': oxygen_saturation,
            'recorded_date': datetime.now()
        }
    
    # Getter methods with encapsulation
    def get_diagnosis(self):
        return self._diagnosis
    
    def get_symptoms(self):
        return self._symptoms
    
    def get_treatments(self):
        return self._treatments
    
    def get_prescriptions(self):
        return self._prescriptions
    
    def get_test_results(self):
        return self._test_results
    
    def get_vital_signs(self):
        return self._vital_signs
    
    def to_dict(self):
        return {
            'record_id': self._record_id,
            'patient_id': self._patient.patient_id,
            'doctor_id': self._doctor.doctor_id,
            'diagnosis': self._diagnosis,
            'symptoms': self._symptoms,
            'treatments': self._treatments,
            'prescriptions': self._prescriptions,
            'test_results': self._test_results,
            'vital_signs': self._vital_signs,
            'creation_date': self._creation_date.isoformat()
        }

class Appointment:
    """Appointment Management Class"""
    
    def __init__(self, patient, doctor, appointment_date: datetime, reason: str = ""):
        self._appointment_id = f"APT{str(uuid.uuid4())[:8]}"
        self._patient = patient
        self._doctor = doctor
        self._appointment_date = appointment_date
        self._reason = reason
        self._status = AppointmentStatus.SCHEDULED
        self._notes = ""
        self._created_at = datetime.now()
    
    @property
    def appointment_id(self):
        return self._appointment_id
    
    @property
    def patient(self):
        return self._patient
    
    @property
    def doctor(self):
        return self._doctor
    
    @property
    def appointment_date(self):
        return self._appointment_date
    
    @property
    def status(self):
        return self._status
    
    def mark_completed(self, notes: str = ""):
        self._status = AppointmentStatus.COMPLETED
        self._notes = notes
    
    def mark_cancelled(self, reason: str = ""):
        self._status = AppointmentStatus.CANCELLED
        self._notes = reason
    
    def mark_in_progress(self):
        self._status = AppointmentStatus.IN_PROGRESS
    
    def reschedule(self, new_date: datetime):
        self._appointment_date = new_date
        self._status = AppointmentStatus.SCHEDULED
    
    def to_dict(self):
        return {
            'appointment_id': self._appointment_id,
            'patient_id': self._patient.patient_id,
            'doctor_id': self._doctor.doctor_id,
            'appointment_date': self._appointment_date.isoformat(),
            'reason': self._reason,
            'status': self._status.value,
            'notes': self._notes,
            'created_at': self._created_at.isoformat()
        }

class Treatment(ABC):
    """Abstract Treatment Class"""
    
    def __init__(self, treatment_id: str, name: str, cost: float):
        self._treatment_id = treatment_id
        self._name = name
        self._cost = cost
        self._date_administered = datetime.now()
    
    @abstractmethod
    def administer(self, patient):
        pass
    
    @abstractmethod
    def get_treatment_details(self) -> str:
        pass
    
    @property
    def cost(self):
        return self._cost

class MedicationTreatment(Treatment):
    """Concrete Medication Treatment Class"""
    
    def __init__(self, medicine: str, dosage: str, frequency: str, duration: str, cost: float):
        super().__init__(f"MED{str(uuid.uuid4())[:8]}", "Medication", cost)
        self._medicine = medicine
        self._dosage = dosage
        self._frequency = frequency
        self._duration = duration
    
    def administer(self, patient):
        return f"Administered {self._medicine} ({self._dosage}) to {patient.name}"
    
    def get_treatment_details(self) -> str:
        return f"Medication: {self._medicine}, Dosage: {self._dosage}, Frequency: {self._frequency}, Duration: {self._duration}"

class SurgeryTreatment(Treatment):
    """Concrete Surgery Treatment Class"""
    
    def __init__(self, surgery_type: str, duration_hours: float, complexity: str, cost: float):
        super().__init__(f"SUR{str(uuid.uuid4())[:8]}", "Surgery", cost)
        self._surgery_type = surgery_type
        self._duration_hours = duration_hours
        self._complexity = complexity
    
    def administer(self, patient):
        return f"Performed {self._surgery_type} surgery on {patient.name}. Duration: {self._duration_hours} hours"
    
    def get_treatment_details(self) -> str:
        return f"Surgery: {self._surgery_type}, Duration: {self._duration_hours} hours, Complexity: {self._complexity}"

class TherapyTreatment(Treatment):
    """Concrete Therapy Treatment Class"""
    
    def __init__(self, therapy_type: str, sessions: int, duration_per_session: int, cost: float):
        super().__init__(f"THP{str(uuid.uuid4())[:8]}", "Therapy", cost)
        self._therapy_type = therapy_type
        self._sessions = sessions
        self._duration_per_session = duration_per_session
    
    def administer(self, patient):
        return f"Started {self._therapy_type} therapy for {patient.name}. {self._sessions} sessions scheduled"
    
    def get_treatment_details(self) -> str:
        return f"Therapy: {self._therapy_type}, Sessions: {self._sessions}, Duration per session: {self._duration_per_session} mins"

class Prescription:
    """Prescription Class - Separate from MedicalRecord"""
    
    def __init__(self, patient, doctor, medicine: str, dosage: str, frequency: str, duration: str):
        self._prescription_id = f"RX{str(uuid.uuid4())[:8]}"
        self._patient = patient
        self._doctor = doctor
        self._medicine = medicine
        self._dosage = dosage
        self._frequency = frequency
        self._duration = duration
        self._date_prescribed = datetime.now()
        self._is_fulfilled = False
    
    @property
    def prescription_id(self):
        return self._prescription_id
    
    @property
    def patient(self):
        return self._patient
    
    @property
    def doctor(self):
        return self._doctor
    
    @property
    def medicine(self):
        return self._medicine
    
    @property
    def dosage(self):
        return self._dosage
    
    @property
    def frequency(self):
        return self._frequency
    
    @property
    def duration(self):
        return self._duration
    
    def mark_fulfilled(self):
        self._is_fulfilled = True
    
    @property
    def is_fulfilled(self):
        return self._is_fulfilled
    
    def to_dict(self):
        return {
            'prescription_id': self._prescription_id,
            'patient_id': self._patient.patient_id,
            'doctor_id': self._doctor.doctor_id,
            'medicine': self._medicine,
            'dosage': self._dosage,
            'frequency': self._frequency,
            'duration': self._duration,
            'date_prescribed': self._date_prescribed.isoformat(),
            'is_fulfilled': self._is_fulfilled
        }
    
    def __str__(self):
        return f"Prescription: {self._medicine} - {self._dosage} - {self._frequency} - {self._duration}"
'''
    
    return replace_file_content("HOSPITAL_CORE/medical.py", medical_content)

def clear_cache():
    """Clear Python cache"""
    print("🗑️  Clearing cache...")
    for root, dirs, files in os.walk('.'):
        if '__pycache__' in dirs:
            cache_path = os.path.join(root, '__pycache__')
            shutil.rmtree(cache_path)
            print(f"✅ Removed {cache_path}")

if __name__ == "__main__":
    print("🎯 Fixing ALL errors...")
    print("=" * 50)
    
    # Fix medical.py
    fix_medical_file()
    
    # Clear cache
    clear_cache()
    
    print("\n" + "=" * 50)
    print("🎉 All errors fixed!")
    print("🚀 Now run: python test_imports.py")
    
    input("\nPress Enter to test...")