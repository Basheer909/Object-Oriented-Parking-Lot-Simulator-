# Parking Lot Simulator

A comprehensive Object-Oriented Parking Lot Management System built in Python, demonstrating solid OOP principles and clean code architecture.

## Project Overview

This is a complete, production-level parking lot management system implemented in Python. It showcases proper object-oriented design patterns including **Encapsulation**, **Inheritance**, **Abstraction**, and **Polymorphism**.

## Features

Core Features:
- Vehicle parking and unparking functionality
- Automatic ticket generation with unique UUIDs
- Dynamic parking slot allocation
- Automatic billing calculation based on parking duration
- Minimum parking charge enforcement
- Real-time parking lot status tracking
- Menu-driven command-line interface (CLI)
- Comprehensive slot management and vehicle tracking

## Project Structure

```
parking_lot/
├── app.py                  # Single all-in-one application file
├── README.md               # Project documentation
└── requirements.txt        # Python dependencies (if any)
```

## OOP Principles Implemented

### 1. **Encapsulation**
- Private attributes prefixed with underscore (`_`)
- Property decorators for controlled access
- Data hiding and access control through methods

```python
class Vehicle:
    def __init__(self, vehicle_number, vehicle_type):
        self._vehicle_number = vehicle_number  # Private attribute
    
    @property
    def vehicle_number(self):  # Controlled access
        return self._vehicle_number
```

### 2. **Inheritance**
- Base `Vehicle` class with subclasses: `Car`, `Bike`, `Truck`
- Subclasses inherit properties and behavior from parent class
- Method overriding in subclasses

```python
class Vehicle(ABC):
    pass

class Car(Vehicle):
    def __init__(self, vehicle_number):
        super().__init__(vehicle_number, "Car")
```

### 3. **Abstraction**
- Abstract base class `Vehicle` with abstract method `get_details()`
- Hiding complex logic behind simple interfaces
- Focusing on "what" rather than "how"

```python
class Vehicle(ABC):
    @abstractmethod
    def get_details(self):
        pass
```

### 4. **Polymorphism**
- Multiple implementations of `get_details()` method in subclasses
- Runtime method resolution
- Different vehicle types behave differently based on their class

```python
class Car(Vehicle):
    def get_details(self):
        return f"Car - Vehicle Number: {self._vehicle_number}"

class Bike(Vehicle):
    def get_details(self):
        return f"Bike - Vehicle Number: {self._vehicle_number}"
```

## Class Documentation

### Models

#### **Vehicle (Abstract Base Class)**
- **Purpose:** Defines the interface for all vehicle types
- **Attributes:**
  - `vehicle_number`: License plate or vehicle identifier
  - `vehicle_type`: Type of vehicle (Car, Bike, Truck)
- **Methods:**
  - `get_details()`: Abstract method for getting vehicle information

#### **Car, Bike, Truck**
- **Purpose:** Concrete implementations of vehicle types
- **Inheritance:** Inherit from `Vehicle`
- **Implementation:** Each implements `get_details()` method

#### **ParkingSlot**
- **Purpose:** Represents a single parking slot
- **Attributes:**
  - `slot_id`: Unique identifier
  - `slot_type`: Type of slot (Car, Bike, Truck)
  - `is_occupied`: Occupancy status
  - `assigned_vehicle`: Currently parked vehicle
- **Methods:**
  - `assign_vehicle(vehicle)`: Park a vehicle
  - `remove_vehicle()`: Remove parked vehicle
  - `get_details()`: Get slot information

#### **Ticket**
- **Purpose:** Manages parking tickets and billing
- **Attributes:**
  - `ticket_id`: Unique UUID
  - `vehicle`: Parked vehicle reference
  - `slot`: Assigned parking slot
  - `entry_time`: Entry timestamp
  - `exit_time`: Exit timestamp
- **Methods:**
  - `mark_exit()`: Mark vehicle exit
  - `calculate_bill()`: Calculate parking charge
  - `get_details()`: Get ticket information
- **Pricing:**
  - Hourly Rate: ₹50/hour
  - Minimum Charge: ₹30

#### **ParkingLot (Main Controller)**
- **Purpose:** Manages entire parking lot system
- **Attributes:**
  - `name`: Parking lot name
  - `slots`: Dictionary of all parking slots
  - `tickets`: Dictionary of all issued tickets
  - `parked_vehicles`: Tracking of parked vehicles
- **Methods:**
  - `park_vehicle(vehicle)`: Park a vehicle
  - `unpark_vehicle(vehicle_number)`: Remove vehicle and calculate bill
  - `find_available_slot(vehicle_type)`: Find free slots
  - `display_available_slots()`: Show available slots
  - `display_parked_vehicles()`: List parked vehicles
  - `get_parking_lot_status()`: Get lot statistics

## Installation & Usage

### Prerequisites
- Python 3.7 or higher
- No external dependencies required (uses only standard library)

### Running the Application

1. **Navigate to the project directory:**
   ```bash
   cd parking_lot
   ```

2. **Run the main application:**
   ```bash
   python main.py
   ```

3. **Follow the menu prompts:**
   - The interactive CLI will guide you through all operations

### Usage Examples
application:**
   ```bash
   python app
1. Initialize Parking Lot
   - Name: "Downtown Parking"
   - Car slots: 10
   - Bike slots: 5
   - Truck slots: 2

2. Park Vehicle
   - Vehicle Number: "HR-26-AB-1234"
   - Vehicle Type: Car

3. Vehicle parked successfully with:
   - Ticket ID: "a1b2c3d4-e5f6-..."
   - Slot: C-001
```

**Example 2: Unpark and Calculate Bill**
```
3. Unpark Vehicle
   - Vehicle Number: "HR-26-AB-1234"

Bill Details:
- Entry: 2026-02-27 10:00:00
- Exit: 2026-02-27 12:30:00
- Duration: 3 hours
- Charge: ₹150 (3 hours × ₹50/hour)
```

## Key Features Explained

### Automatic Ticket Generation
- Uses Python's `uuid` module for unique ticket IDs
- Captures entry time automatically
- Tracks slot and vehicle assignment

### Billing System
```
Duration Calculation:
- Entry: 10:00 AM
- Exit: 11:45 AM
- Duration: 2 hours (rounded up)
- Bill: 2 × ₹50 = ₹100

Minimum Charge:
- If calculated bill < ₹30, charge ₹30 (minimum)
```

### Slot Management
- Slots allocated by vehicle type
- Only matching vehicle types can use slots
- Automatic slot freeing after vehicle exit

### Error Handling
- Input validation for all user entries
- Vehicle duplication prevention
- Parking capacity checks
- Invalid vehicle type handling

## Code Quality

**Clean Code Principles:**
- Meaningful variable and method names
- Single responsibility principle
- DRY (Don't Repeat Yourself)
- Comprehensive comments and docstrings
- Type hints for clarity

**Best Practices:**
- Proper use of properties and encapsulation
- Exception handling and error messages
- Input validation
- Resource cleanup
- Clear separation of concerns

## Sample Output

```
======================================================================
PARKING LOT SIMULATOR - MAIN MENU
======================================================================
1. Initialize Parking Lot
2. Park Vehicle
3. Unpark Vehicle
4. Display Available Slots
5. Display Parked Vehicles
6. Parking Lot Status
7. Exit
======================================================================

======================================================================
PARKING LOT STATUS
======================================================================
Name: Downtown Parking
Total Slots: 17
Occupied Slots: 1
Available Slots: 16
Currently Parked Vehicles: 1
Usage: 5.88%
======================================================================
```

## Testing the System

1. **Initialize a parking lot** with various capacities
2. **Park multiple vehicles** of different types
3. **Check available slots** at different times
4. **Unpark vehicles** and verify billing calculations
5. **Monitor parking lot status** in real-time

## Future Enhancements

Potential features for expansion:
- Database integration for persistent storage
- Member/subscription management
- Payment system integration
- Vehicle search and notification capabilities
- Multi-level parking lot support
- Reserved slots
- Time-based pricing tiers
- SMS/Email notifications
- Reporting and analytics dashboard

## Author Notes

This project demonstrates:
- Proper OOP architecture in Python
- Production-level code organization
- Real-world business logic implementation
- User-friendly CLI design
- Comprehensive error handling
- Professional documentation

## License

This project is open source and available for educational purposes.

---

**Version:** 1.0.0  
**Last Updated:** February 2026  
**Python Version:** 3.7+
