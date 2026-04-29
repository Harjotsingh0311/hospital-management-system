import re
from datetime import datetime

class Validators:
    """Validation utilities for the application"""
    
    @staticmethod
    def validate_name(name: str) -> bool:
        """Validate person name"""
        if not name or len(name.strip()) < 2:
            return False
        return bool(re.match(r'^[a-zA-Z\s\.\-]+$', name))
    
    @staticmethod
    def validate_age(age: str) -> bool:
        """Validate age"""
        try:
            age_int = int(age)
            return 0 <= age_int <= 150
        except ValueError:
            return False
    
    @staticmethod
    def validate_contact(contact: str) -> bool:
        """Validate contact number"""
        # Indian phone number format
        return bool(re.match(r'^[6-9]\d{9}$', contact))
    
    @staticmethod
    def validate_email(email: str) -> bool:
        """Validate email address"""
        pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
        return bool(re.match(pattern, email))
    
    @staticmethod
    def validate_license(license: str) -> bool:
        """Validate medical license number"""
        return bool(re.match(r'^[A-Z]{2,3}/\d{4,6}/\d{2}$', license))
    
    @staticmethod
    def validate_date(date_str: str) -> bool:
        """Validate date string"""
        try:
            datetime.strptime(date_str, '%Y-%m-%d')
            return True
        except ValueError:
            return False
    
    @staticmethod
    def validate_time(time_str: str) -> bool:
        """Validate time string"""
        try:
            datetime.strptime(time_str, '%H:%M')
            return True
        except ValueError:
            return False
    
    @staticmethod
    def validate_amount(amount: str) -> bool:
        """Validate monetary amount"""
        try:
            amt = float(amount)
            return amt >= 0
        except ValueError:
            return False