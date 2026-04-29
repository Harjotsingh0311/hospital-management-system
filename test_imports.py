#!/usr/bin/env python3
"""
Test script to check if all imports work correctly
"""

print("🧪 Testing imports...")

try:
    from HOSPITAL_CORE import Hospital
    print("✅ Hospital import successful")
    
    from HOSPITAL_CORE.billing import Bill, OPBill, IPDBill, EmergencyBill
    print("✅ Billing imports successful")
    
    from HOSPITAL_CORE.patient import Patient, OPDPatient, IPDPatient, EmergencyPatient
    print("✅ Patient imports successful")
    
    from HOSPITAL_CORE.staff import Doctor, Nurse, Receptionist, Admin
    print("✅ Staff imports successful")
    
    print("\n🎉 All imports working! System ready to run.")
    
except ImportError as e:
    print(f"❌ Import error: {e}")
    print("\n🔧 Check the files mentioned above for OPDPatient references")
    
except Exception as e:
    print(f"❌ Other error: {e}")

input("\nPress Enter to exit...")