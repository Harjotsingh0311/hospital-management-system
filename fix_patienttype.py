#!/usr/bin/env python3
"""
Fix the PatientType import error
"""

import os
import shutil

def fix_init_file():
    """Fix the __init__.py file to include PatientType"""
    init_file = "HOSPITAL_CORE/__init__.py"
    
    if os.path.exists(init_file):
        print(f"🔧 Fixing {init_file}...")
        
        with open(init_file, 'r', encoding='utf-8') as f:
            content = f.read()
        
        # Replace the patient import line
        old_import = "from .patient import Patient, IPDPatient, OPDPatient, EmergencyPatient"
        new_import = "from .patient import Patient, IPDPatient, OPDPatient, EmergencyPatient, PatientType"
        
        if old_import in content:
            content = content.replace(old_import, new_import)
            print("✅ Fixed patient imports")
        
        # Replace the __all__ list
        old_all = "'Patient', 'IPDPatient', 'OPDPatient', 'EmergencyPatient'"
        new_all = "'Patient', 'IPDPatient', 'OPDPatient', 'EmergencyPatient', 'PatientType'"
        
        if old_all in content:
            content = content.replace(old_all, new_all)
            print("✅ Fixed __all__ exports")
        
        # Write back the fixed content
        with open(init_file, 'w', encoding='utf-8') as f:
            f.write(content)
            
        print("✅ Updated __init__.py successfully!")
    else:
        print(f"❌ {init_file} not found")

def clear_cache():
    """Clear Python cache"""
    print("🗑️  Clearing cache...")
    for root, dirs, files in os.walk('.'):
        if '__pycache__' in dirs:
            cache_path = os.path.join(root, '__pycache__')
            shutil.rmtree(cache_path)
            print(f"✅ Removed {cache_path}")

if __name__ == "__main__":
    print("🎯 Fixing PatientType import...")
    print("=" * 50)
    
    fix_init_file()
    print()
    clear_cache()
    
    print("\n" + "=" * 50)
    print("🎉 PatientType fix applied!")
    print("🚀 Now run: python run_system.py")
    
    input("\nPress Enter to run the system...")