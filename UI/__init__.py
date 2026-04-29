# UI package
from .login_window import LoginWindow
from .main_dashboard import MainDashboard
from .patient_management import PatientManagement
from .doctor_management import DoctorManagement
from .billing_management import BillingManagement
from .appointment_management import AppointmentManagement  # ADD THIS LINE

__all__ = [
    'LoginWindow', 
    'MainDashboard', 
    'PatientManagement', 
    'DoctorManagement', 
    'BillingManagement',
    'AppointmentManagement'  # ADD THIS LINE
]