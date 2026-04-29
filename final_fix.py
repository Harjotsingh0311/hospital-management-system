#!/usr/bin/env python3
"""
FINAL FIX - Fix all remaining import issues
"""

import os
import shutil

def fix_init_file():
    """Fix the __init__.py file with ALL required imports"""
    init_content = '''# Package initialization
from .hospital import Hospital
from .person import Person
from .patient import Patient, IPDPatient, OPDPatient, EmergencyPatient, PatientType
from .staff import Doctor, Nurse, Receptionist, Admin, Department, Specialization
from .medical import MedicalRecord, Appointment, Prescription, Treatment
from .billing import Bill, IPDBill, OPBill, EmergencyBill
from .database import DatabaseManager

__all__ = [
    'Hospital', 'Person', 'Patient', 'IPDPatient', 'OPDPatient', 'EmergencyPatient', 'PatientType',
    'Doctor', 'Nurse', 'Receptionist', 'Admin', 'Department', 'Specialization',
    'MedicalRecord', 'Appointment', 'Prescription', 'Treatment', 'Bill', 'IPDBill', 'OPBill', 'EmergencyBill',
    'DatabaseManager'
]
'''
    
    with open("HOSPITAL_CORE/__init__.py", 'w', encoding='utf-8') as f:
        f.write(init_content)
    print("✅ Fixed __init__.py with ALL imports")

def check_folder_structure():
    """Check if folder structure is correct"""
    print("📁 Checking folder structure...")
    
    required_folders = [
        "HOSPITAL_CORE",
        "ui", 
        "utils",
        "data"
    ]
    
    required_files = [
        "HOSPITAL_CORE/__init__.py",
        "HOSPITAL_CORE/hospital.py",
        "HOSPITAL_CORE/person.py", 
        "HOSPITAL_CORE/patient.py",
        "HOSPITAL_CORE/staff.py",
        "HOSPITAL_CORE/medical.py",
        "HOSPITAL_CORE/billing.py",
        "HOSPITAL_CORE/database.py",
        "ui/__init__.py",
        "ui/login_window.py",
        "ui/main_dashboard.py", 
        "ui/patient_management.py",
        "ui/doctor_management.py",
        "ui/billing_management.py",
        "utils/__init__.py",
        "utils/validators.py",
        "utils/helpers.py",
        "main.py",
        "run_system.py"
    ]
    
    for folder in required_folders:
        if os.path.exists(folder):
            print(f"✅ {folder}/")
        else:
            print(f"❌ {folder}/ - MISSING")
    
    for file in required_files:
        if os.path.exists(file):
            print(f"✅ {file}")
        else:
            print(f"❌ {file} - MISSING")

def clear_cache():
    """Clear ALL Python cache"""
    print("🗑️  Clearing cache...")
    cache_found = False
    for root, dirs, files in os.walk('.'):
        if '__pycache__' in dirs:
            cache_path = os.path.join(root, '__pycache__')
            shutil.rmtree(cache_path)
            print(f"✅ Removed {cache_path}")
            cache_found = True
    
    if not cache_found:
        print("✅ No cache found")

def test_all_imports():
    """Test if ALL imports work"""
    print("🧪 Testing ALL imports...")
    
    try:
        from HOSPITAL_CORE import Hospital, Person, Patient, IPDPatient, OPDPatient, EmergencyPatient
        from HOSPITAL_CORE import Doctor, Nurse, Receptionist, Admin, Department, Specialization
        from HOSPITAL_CORE import MedicalRecord, Appointment, Prescription, Treatment
        from HOSPITAL_CORE import Bill, IPDBill, OPBill, EmergencyBill, DatabaseManager
        
        print("✅ ALL HOSPITAL_CORE imports successful!")
        
        # Test UI imports
        from UI import LoginWindow, MainDashboard, PatientManagement, DoctorManagement, BillingManagement
        print("✅ ALL UI imports successful!")
        
        # Test utils imports  
        from UTILS import Validators, Helpers
        print("✅ ALL utils imports successful!")
        
        return True
        
    except ImportError as e:
        print(f"❌ Import error: {e}")
        return False
    except Exception as e:
        print(f"❌ Other error: {e}")
        return False

if __name__ == "__main__":
    print("🎯 APPLYING FINAL FIX...")
    print("=" * 60)
    
    # Check structure
    check_folder_structure()
    print()
    
    # Fix init file
    fix_init_file()
    print()
    
    # Clear cache
    clear_cache()
    print()
    
    # Test imports
    print("🔍 Testing imports after fix...")
    if test_all_imports():
        print("\n🎉 SUCCESS! All imports are working!")
        print("🚀 Now run: python run_system.py")
    else:
        print("\n❌ Some imports still failing. Let's debug...")
    
    print("\n" + "=" * 60)
    input("Press Enter to continue...")