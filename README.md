# 🏥 CityCare Hospital Management System (OOP Based)

A **modular Hospital Management System** built using **Python and Object-Oriented Programming (OOP)** principles.
The system provides a **Reception Portal and Patient Portal** to manage hospital operations such as patients, doctors, appointments, billing, and ambulance requests.

This project demonstrates **real-world application of OOP concepts** including Encapsulation, Inheritance, Polymorphism, Abstraction, and Composition.

---

# 🚀 Features

### 👩‍⚕️ Patient Management

* Register new patients
* View patient records
* Edit patient information
* Manage patient contact and visit type

### 👨‍⚕️ Doctor Management

* View doctor directory
* Update doctor details
* Department and specialization management

### 📅 Appointment System

* Book appointments
* View appointment records
* Cancel appointments
* Automatic appointment expiry handling

### 💳 Billing System

* Generate patient bills
* Payment status tracking
* Multiple payment modes

### 🚑 Ambulance Request System

* Emergency ambulance request
* Patient pickup information
* Ambulance assignment

### 🔐 Reception Portal

* Secure receptionist login
* Administrative controls for hospital operations

### 🧾 Patient Portal

* View doctors
* Book appointments
* Check appointment status
* Request ambulance services

---

# 🧠 OOP Concepts Implemented

| Concept           | Implementation                                  |
| ----------------- | ----------------------------------------------- |
| **Encapsulation** | Database logic hidden inside `DatabaseManager`  |
| **Inheritance**   | `Patient` and `Staff` inherit from `Person`     |
| **Polymorphism**  | Different appointment types & billing modes     |
| **Abstraction**   | `HospitalSystem` provides simplified operations |
| **Composition**   | `HospitalSystem` contains `DatabaseManager`     |

---

# 🏗 Project Architecture

```
HOSPITAL
│
├── DATA
│   └── hospital_data.db
│
├── HOSPITAL_CORE
│   ├── billing.py
│   ├── database.py
│   ├── hospital.py
│   ├── medical.py
│   ├── patient.py
│   ├── person.py
│   └── staff.py
│
├── UI
│   ├── appointment_management.py
│   ├── billing_management.py
│   ├── doctor_management.py
│   ├── login_window.py
│   ├── main_dashboard.py
│   └── patient_management.py
│
├── UTILS
│   ├── helpers.py
│   └── validators.py
│
├── main.py
└── run_system.py
```

---

# ⚙️ Tech Stack

* **Language:** Python
* **Database:** SQLite
* **UI Framework:** Tkinter / Streamlit (depending on module)
* **Architecture:** Object-Oriented Programming

---

# 🗃 Database

The system uses **SQLite** as the backend database.

Tables include:

* Patients
* Doctors
* Appointments
* Bills
* Users
* Ambulances
* Ambulance Requests

---

# ▶️ How to Run the Project

### 1️⃣ Clone the repository

```bash
git clone https://github.com/yourusername/hospital-management-system.git
```

### 2️⃣ Navigate to project folder

```bash
cd hospital-management-system
```

### 3️⃣ Run the system

```bash
python run_system.py
```

or

```bash
python main.py
```

---

# 📊 Key Highlights

✔ Fully OOP based architecture
✔ Modular code structure
✔ Realistic hospital workflow simulation
✔ Extendable system design
✔ Separation of UI, Core Logic, and Utilities

---

# 📚 Learning Outcomes

This project helped in understanding:

* Object-Oriented Design
* Modular Python Architecture
* Database integration with Python
* Real-world system modelling
* UI interaction with backend logic

---

# 👨‍💻 Author

**Harjot Singh**
B.Tech Computer Science

---

# ⭐ Future Improvements

* Doctor availability scheduling
* Online payment gateway
* Patient medical history visualization
* Analytics dashboard for hospital statistics
* Web deployment

---

# 📜 License

This project is for **educational purposes** as part of an Object-Oriented Programming course.
