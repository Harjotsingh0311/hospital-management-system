#!/usr/bin/env python3
"""
Diagnostic script to find the import error
"""

import os
import sys

print("🔍 Searching for OPDPatient references in billing module...")

# Check billing.py file
billing_file = "HOSPITAL_CORE/billing.py"
if os.path.exists(billing_file):
    print(f"📁 Checking {billing_file}")
    with open(billing_file, 'r', encoding='utf-8') as f:
        content = f.read()
        if 'OPDPatient' in content:
            print("❌ FOUND: OPDPatient in billing.py")
            # Find the line
            for i, line in enumerate(content.split('\n'), 1):
                if 'OPDPatient' in line:
                    print(f"   Line {i}: {line.strip()}")
        else:
            print("✅ No OPDPatient found in billing.py")

# Check __init__.py file
init_file = "HOSPITAL_CORE/__init__.py"
if os.path.exists(init_file):
    print(f"\n📁 Checking {init_file}")
    with open(init_file, 'r', encoding='utf-8') as f:
        content = f.read()
        if 'OPDPatient' in content and 'billing' in content:
            print("❌ FOUND: OPDPatient import from billing in __init__.py")
            for i, line in enumerate(content.split('\n'), 1):
                if 'OPDPatient' in line and 'billing' in line:
                    print(f"   Line {i}: {line.strip()}")

# Check hospital.py file
hospital_file = "HOSPITAL_CORE/hospital.py"
if os.path.exists(hospital_file):
    print(f"\n📁 Checking {hospital_file}")
    with open(hospital_file, 'r', encoding='utf-8') as f:
        content = f.read()
        if 'OPDPatient' in content and 'billing' in content:
            print("❌ FOUND: OPDPatient import from billing in hospital.py")
            for i, line in enumerate(content.split('\n'), 1):
                if 'OPDPatient' in line and 'billing' in line:
                    print(f"   Line {i}: {line.strip()}")

print("\n🎯 Suggested fix: Replace ALL OPDPatient references in billing imports with OPBill")

input("\nPress Enter to apply automatic fix...")