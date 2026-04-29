#!/usr/bin/env python3
"""
Apply the exact fixes needed based on diagnostic
"""

import os

def fix_hospital_file():
    """Fix the import in hospital.py"""
    hospital_file = "HOSPITAL_CORE/hospital.py"
    
    if os.path.exists(hospital_file):
        print(f"🔧 Fixing {hospital_file}...")
        
        with open(hospital_file, 'r', encoding='utf-8') as f:
            content = f.read()
        
        # Replace the problematic import line
        old_import = "from .billing import Bill, OPDPatient, IPDBill, EmergencyBill"
        new_import = "from .billing import Bill, OPBill, IPDBill, EmergencyBill"
        
        if old_import in content:
            content = content.replace(old_import, new_import)
            print("✅ Fixed import in hospital.py")
        else:
            print("⚠️  Import line not found - might already be fixed")
        
        # Write back the fixed content
        with open(hospital_file, 'w', encoding='utf-8') as f:
            f.write(content)
    else:
        print(f"❌ {hospital_file} not found")

def fix_billing_comment():
    """Fix the comment in billing.py"""
    billing_file = "HOSPITAL_CORE/billing.py"
    
    if os.path.exists(billing_file):
        print(f"🔧 Fixing comment in {billing_file}...")
        
        with open(billing_file, 'r', encoding='utf-8') as f:
            content = f.read()
        
        # Fix the comment (optional, but good for clarity)
        old_comment = "class OPBill(Bill):  # CHANGED FROM OPDPatient to OPBill"
        new_comment = "class OPBill(Bill):"
        
        if old_comment in content:
            content = content.replace(old_comment, new_comment)
            print("✅ Fixed comment in billing.py")
        
        # Write back the fixed content
        with open(billing_file, 'w', encoding='utf-8') as f:
            f.write(content)
    else:
        print(f"❌ {billing_file} not found")

def clear_cache():
    """Clear Python cache"""
    import shutil
    
    print("🗑️  Clearing cache...")
    for root, dirs, files in os.walk('.'):
        if '__pycache__' in dirs:
            cache_path = os.path.join(root, '__pycache__')
            shutil.rmtree(cache_path)
            print(f"✅ Removed {cache_path}")

if __name__ == "__main__":
    print("🎯 Applying exact fixes from diagnostic...")
    print("=" * 50)
    
    fix_hospital_file()
    print()
    fix_billing_comment()
    print()
    clear_cache()
    
    print("\n" + "=" * 50)
    print("🎉 All fixes applied!")
    print("🚀 Now run: python test_imports.py")
    
    input("\nPress Enter to test...")