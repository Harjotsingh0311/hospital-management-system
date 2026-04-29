from abc import ABC, abstractmethod
from datetime import datetime
import uuid

class Bill(ABC):
    """Abstract Bill Class - Polymorphism Example"""
    
    def __init__(self, patient, bill_date: datetime = None):
        self._bill_id = f"BILL{str(uuid.uuid4())[:8]}"
        self._patient = patient
        self._bill_date = bill_date or datetime.now()
        self._items = []
        self._total_amount = 0.0
        self._paid_amount = 0.0
        self._status = "Pending"
        self._tax_rate = 0.18  # 18% tax
    
    @property
    def bill_id(self):
        return self._bill_id
    
    @property
    def patient(self):
        return self._patient
    
    @property
    def total_amount(self):
        return self._total_amount
    
    @property
    def paid_amount(self):
        return self._paid_amount
    
    @property
    def status(self):
        return self._status
    
    def add_item(self, description: str, amount: float, quantity: int = 1):
        item_total = amount * quantity
        self._items.append({
            'item_id': str(uuid.uuid4())[:6],
            'description': description,
            'amount': amount,
            'quantity': quantity,
            'total': item_total
        })
        self._calculate_total()
    
    def _calculate_total(self):
        subtotal = sum(item['total'] for item in self._items)
        tax = subtotal * self._tax_rate
        self._total_amount = subtotal + tax
    
    def make_payment(self, amount: float):
        self._paid_amount += amount
        if self._paid_amount >= self._total_amount:
            self._status = "Paid"
        elif self._paid_amount > 0:
            self._status = "Partially Paid"
    
    def get_balance(self):
        return self._total_amount - self._paid_amount
    
    @abstractmethod
    def generate_bill_details(self) -> str:
        pass
    
    def to_dict(self):
        return {
            'bill_id': self._bill_id,
            'patient_id': self._patient.patient_id,
            'bill_date': self._bill_date.isoformat(),
            'items': self._items,
            'total_amount': self._total_amount,
            'paid_amount': self._paid_amount,
            'status': self._status,
            'balance': self.get_balance()
        }

class OPBill(Bill):
    """OPD Bill - Specific billing for Outpatients"""
    
    def __init__(self, patient, consultation_fee: float = 500.0):
        super().__init__(patient)
        self._consultation_fee = consultation_fee
        # Auto-add consultation fee for OPD
        self.add_item("Doctor Consultation", consultation_fee)
    
    def generate_bill_details(self) -> str:
        details = f"OPD BILL - {self._patient.name}\n"
        details += f"Consultation Fee: ₹{self._consultation_fee}\n"
        details += f"Total Amount: ₹{self._total_amount}\n"
        details += f"Status: {self._status}\n"
        return details
    
    def add_medicine_charges(self, medicine_name: str, cost: float):
        self.add_item(f"Medicine - {medicine_name}", cost)
    
    def add_test_charges(self, test_name: str, cost: float):
        self.add_item(f"Diagnostic Test - {test_name}", cost)

class IPDBill(Bill):
    """IPD Bill - Specific billing for Inpatients with room charges"""
    
    def __init__(self, patient, room_charges_per_day: float, estimated_stay_days: int):
        super().__init__(patient)
        self._room_charges_per_day = room_charges_per_day
        self._estimated_stay_days = estimated_stay_days
        self._admission_date = datetime.now()
        
        # Auto-add room charges
        total_room_charges = room_charges_per_day * estimated_stay_days
        self.add_item(f"Room Charges ({estimated_stay_days} days)", total_room_charges)
    
    def generate_bill_details(self) -> str:
        details = f"IPD BILL - {self._patient.name}\n"
        details += f"Room Charges: ₹{self._room_charges_per_day}/day\n"
        details += f"Estimated Stay: {self._estimated_stay_days} days\n"
        details += f"Total Amount: ₹{self._total_amount}\n"
        details += f"Status: {self._status}\n"
        return details
    
    def add_surgery_charges(self, surgery_type: str, cost: float):
        self.add_item(f"Surgery - {surgery_type}", cost)
    
    def add_nursing_charges(self, days: int, cost_per_day: float):
        total_nursing_charges = days * cost_per_day
        self.add_item(f"Nursing Care ({days} days)", total_nursing_charges)
    
    def add_therapy_charges(self, therapy_type: str, sessions: int, cost_per_session: float):
        total_therapy_charges = sessions * cost_per_session
        self.add_item(f"Therapy - {therapy_type} ({sessions} sessions)", total_therapy_charges)

class EmergencyBill(Bill):
    """Emergency Bill - Specific billing for Emergency cases"""
    
    def __init__(self, patient, emergency_fee: float = 1000.0):
        super().__init__(patient)
        self._emergency_fee = emergency_fee
        # Auto-add emergency fee
        self.add_item("Emergency Service Fee", emergency_fee)
    
    def generate_bill_details(self) -> str:
        details = f"EMERGENCY BILL - {self._patient.name}\n"
        details += f"Emergency Fee: ₹{self._emergency_fee}\n"
        details += f"Total Amount: ₹{self._total_amount}\n"
        details += f"Status: {self._status}\n"
        return details
    
    def add_emergency_procedure(self, procedure: str, cost: float):
        self.add_item(f"Emergency Procedure - {procedure}", cost)
    
    def add_ambulance_charges(self, distance: float, cost_per_km: float = 50.0):
        ambulance_charge = distance * cost_per_km
        self.add_item(f"Ambulance Service ({distance} km)", ambulance_charge)