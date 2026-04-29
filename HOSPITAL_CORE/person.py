from abc import ABC, abstractmethod
from datetime import datetime
import uuid

class Person(ABC):
    """Abstract Base Class for all persons in hospital"""
    
    def __init__(self, name: str, age: int, contact: str, address: str):
        self._id = str(uuid.uuid4())[:8]  # Encapsulation - protected attribute
        self._name = name
        self._age = age
        self._contact = contact
        self._address = address
        self._registration_date = datetime.now()
    
    # Abstract method - must be implemented by subclasses
    @abstractmethod
    def get_role(self) -> str:
        pass
    
    # Encapsulation with getters and setters
    @property
    def id(self) -> str:
        return self._id
    
    @property
    def name(self) -> str:
        return self._name
    
    @name.setter
    def name(self, value: str):
        if len(value) >= 2:
            self._name = value
        else:
            raise ValueError("Name must be at least 2 characters long")
    
    @property
    def age(self) -> int:
        return self._age
    
    @age.setter
    def age(self, value: int):
        if 0 <= value <= 150:
            self._age = value
        else:
            raise ValueError("Age must be between 0 and 150")
    
    @property
    def contact(self) -> str:
        return self._contact
    
    @contact.setter
    def contact(self, value: str):
        self._contact = value
    
    @property
    def address(self) -> str:
        return self._address
    
    @address.setter
    def address(self, value: str):
        self._address = value
    
    def get_age_category(self) -> str:
        """Polymorphism - different age categories"""
        if self._age < 18:
            return "Pediatric"
        elif 18 <= self._age <= 60:
            return "Adult"
        else:
            return "Geriatric"
    
    def __str__(self) -> str:
        return f"{self.get_role()}: {self._name} (ID: {self._id})"
    
    def to_dict(self) -> dict:
        """Convert object to dictionary for database storage"""
        return {
            'id': self._id,
            'name': self._name,
            'age': self._age,
            'contact': self._contact,
            'address': self._address,
            'registration_date': self._registration_date.isoformat(),
            'role': self.get_role()
        }