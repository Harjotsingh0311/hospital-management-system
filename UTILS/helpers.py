from datetime import datetime, timedelta
import random

class Helpers:
    """Helper utilities for the application"""
    
    @staticmethod
    def generate_random_id(prefix: str, length: int = 8) -> str:
        """Generate random ID with prefix"""
        chars = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789'
        random_part = ''.join(random.choices(chars, k=length))
        return f"{prefix}{random_part}"
    
    @staticmethod
    def format_date(date: datetime) -> str:
        """Format datetime to readable string"""
        return date.strftime('%d-%m-%Y %I:%M %p')
    
    @staticmethod
    def format_currency(amount: float) -> str:
        """Format amount as currency"""
        return f"₹{amount:,.2f}"
    
    @staticmethod
    def calculate_age(birth_date: datetime) -> int:
        """Calculate age from birth date"""
        today = datetime.now()
        return today.year - birth_date.year - ((today.month, today.day) < (birth_date.month, birth_date.day))
    
    @staticmethod
    def get_next_week_dates():
        """Get dates for the next 7 days"""
        today = datetime.now()
        return [today + timedelta(days=i) for i in range(7)]
    
    @staticmethod
    def parse_datetime(date_str: str, time_str: str) -> datetime:
        """Parse date and time strings to datetime object"""
        return datetime.strptime(f"{date_str} {time_str}", '%Y-%m-%d %H:%M')
    
    @staticmethod
    def get_department_doctors(department: str, doctors: list):
        """Filter doctors by department"""
        return [doc for doc in doctors if doc.department.value == department]
    
    @staticmethod
    def get_patients_by_type(patients: list, patient_type: str):
        """Filter patients by type"""
        return [pat for pat in patients if pat.patient_type.value == patient_type]