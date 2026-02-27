"""
Parking Lot Simulator - Complete Single File Application
Object-Oriented implementation with all features in one file
"""

import uuid
from datetime import datetime
from abc import ABC, abstractmethod


# ============================================================================
# VEHICLE CLASSES - Base class and vehicle type implementations
# ============================================================================

class Vehicle(ABC):
    """
    Abstract Base Class for all vehicles.
    Defines the interface that all vehicle types must implement.
    """
    
    def __init__(self, vehicle_number, vehicle_type):
        """Initialize a vehicle."""
        self._vehicle_number = vehicle_number
        self._vehicle_type = vehicle_type
    
    @property
    def vehicle_number(self):
        """Get the vehicle number."""
        return self._vehicle_number
    
    @property
    def vehicle_type(self):
        """Get the vehicle type."""
        return self._vehicle_type
    
    @abstractmethod
    def get_details(self):
        """Abstract method - must be implemented by subclasses."""
        pass


class Car(Vehicle):
    """Car class - Represents a car vehicle."""
    
    def __init__(self, vehicle_number):
        """Initialize a Car."""
        super().__init__(vehicle_number, "Car")
    
    def get_details(self):
        """Get car details."""
        return f"Car - Vehicle Number: {self._vehicle_number}"


class Bike(Vehicle):
    """Bike class - Represents a motorcycle/bike vehicle."""
    
    def __init__(self, vehicle_number):
        """Initialize a Bike."""
        super().__init__(vehicle_number, "Bike")
    
    def get_details(self):
        """Get bike details."""
        return f"Bike - Vehicle Number: {self._vehicle_number}"


class Truck(Vehicle):
    """Truck class - Represents a truck vehicle."""
    
    def __init__(self, vehicle_number):
        """Initialize a Truck."""
        super().__init__(vehicle_number, "Truck")
    
    def get_details(self):
        """Get truck details."""
        return f"Truck - Vehicle Number: {self._vehicle_number}"


# ============================================================================
# PARKING SLOT CLASS - Manages individual parking slots
# ============================================================================

class ParkingSlot:
    """Represents a single parking slot in the parking lot."""
    
    def __init__(self, slot_id, slot_type):
        """Initialize a parking slot."""
        self._slot_id = slot_id
        self._slot_type = slot_type
        self._is_occupied = False
        self._assigned_vehicle = None
    
    @property
    def slot_id(self):
        """Get the slot ID."""
        return self._slot_id
    
    @property
    def slot_type(self):
        """Get the slot type."""
        return self._slot_type
    
    @property
    def is_occupied(self):
        """Check if slot is occupied."""
        return self._is_occupied
    
    @property
    def assigned_vehicle(self):
        """Get the assigned vehicle."""
        return self._assigned_vehicle
    
    def assign_vehicle(self, vehicle):
        """Assign a vehicle to this parking slot."""
        if self._is_occupied:
            return False
        
        if vehicle.vehicle_type != self._slot_type:
            return False
        
        self._assigned_vehicle = vehicle
        self._is_occupied = True
        return True
    
    def remove_vehicle(self):
        """Remove the vehicle from this parking slot."""
        if not self._is_occupied:
            return None
        
        vehicle = self._assigned_vehicle
        self._assigned_vehicle = None
        self._is_occupied = False
        return vehicle
    
    def get_details(self):
        """Get details about this parking slot."""
        status = "Occupied" if self._is_occupied else "Available"
        vehicle_info = self._assigned_vehicle.get_details() if self._is_occupied else "None"
        return f"Slot ID: {self._slot_id} | Type: {self._slot_type} | Status: {status} | Vehicle: {vehicle_info}"


# ============================================================================
# TICKET CLASS - Manages parking tickets and billing
# ============================================================================

class Ticket:
    """Represents a parking ticket issued when a vehicle enters the parking lot."""
    
    HOURLY_RATE = 50
    MINIMUM_CHARGE = 30
    
    def __init__(self, vehicle, slot):
        """Generate a new parking ticket."""
        self._ticket_id = str(uuid.uuid4())
        self._vehicle = vehicle
        self._slot = slot
        self._entry_time = datetime.now()
        self._exit_time = None
    
    @property
    def ticket_id(self):
        """Get the ticket ID."""
        return self._ticket_id
    
    @property
    def vehicle(self):
        """Get the vehicle."""
        return self._vehicle
    
    @property
    def slot(self):
        """Get the parking slot."""
        return self._slot
    
    @property
    def entry_time(self):
        """Get the entry time."""
        return self._entry_time
    
    @property
    def exit_time(self):
        """Get the exit time."""
        return self._exit_time
    
    def mark_exit(self):
        """Mark the vehicle exit time."""
        self._exit_time = datetime.now()
    
    def calculate_bill(self):
        """Calculate the parking bill based on duration."""
        if self._exit_time is None:
            return {
                'hours': 0,
                'amount': 0,
                'minimum_applied': False,
                'status': 'Vehicle still parked'
            }
        
        duration = self._exit_time - self._entry_time
        hours = duration.total_seconds() / 3600
        
        hours = int(hours) if hours == int(hours) else int(hours) + 1
        
        amount = hours * self.HOURLY_RATE
        
        minimum_applied = False
        if amount < self.MINIMUM_CHARGE:
            amount = self.MINIMUM_CHARGE
            minimum_applied = True
        
        return {
            'hours': hours,
            'amount': amount,
            'minimum_applied': minimum_applied,
            'entry_time': self._entry_time.strftime("%Y-%m-%d %H:%M:%S"),
            'exit_time': self._exit_time.strftime("%Y-%m-%d %H:%M:%S")
        }
    
    def get_details(self):
        """Get ticket details."""
        entry = self._entry_time.strftime("%Y-%m-%d %H:%M:%S")
        exit_time = self._exit_time.strftime("%Y-%m-%d %H:%M:%S") if self._exit_time else "Still parked"
        return (f"Ticket ID: {self._ticket_id}\n"
                f"Vehicle: {self._vehicle.get_details()}\n"
                f"Slot: {self._slot.slot_id}\n"
                f"Entry: {entry}\n"
                f"Exit: {exit_time}")


# ============================================================================
# PARKING LOT CLASS - Main controller for the parking lot system
# ============================================================================

class ParkingLot:
    """Main controller class for managing the entire parking lot system."""
    
    def __init__(self, name, car_capacity, bike_capacity, truck_capacity):
        """Initialize the parking lot with specified capacities."""
        self._name = name
        self._capacity = {
            'Car': car_capacity,
            'Bike': bike_capacity,
            'Truck': truck_capacity
        }
        self._slots = {
            'Car': [],
            'Bike': [],
            'Truck': []
        }
        self._tickets = {}
        self._parked_vehicles = {}
        
        self._initialize_slots()
    
    def _initialize_slots(self):
        """Initialize all parking slots based on capacity."""
        slot_counter = 1
        
        for vehicle_type, capacity in self._capacity.items():
            for i in range(capacity):
                slot_id = f"{vehicle_type[0]}-{slot_counter:03d}"
                slot = ParkingSlot(slot_id, vehicle_type)
                self._slots[vehicle_type].append(slot)
                slot_counter += 1
    
    @property
    def name(self):
        """Get the parking lot name."""
        return self._name
    
    def _find_available_slot(self, vehicle_type):
        """Find an available parking slot for the given vehicle type."""
        if vehicle_type not in self._slots:
            return None
        
        for slot in self._slots[vehicle_type]:
            if not slot.is_occupied:
                return slot
        
        return None
    
    def park_vehicle(self, vehicle):
        """Park a vehicle in the parking lot."""
        if vehicle.vehicle_number in self._parked_vehicles:
            return {
                'success': False,
                'ticket': None,
                'message': f"Vehicle {vehicle.vehicle_number} is already parked!",
                'ticket_id': None
            }
        
        slot = self._find_available_slot(vehicle.vehicle_type)
        
        if slot is None:
            return {
                'success': False,
                'ticket': None,
                'message': f"No available {vehicle.vehicle_type} slots in {self._name}!",
                'ticket_id': None
            }
        
        if not slot.assign_vehicle(vehicle):
            return {
                'success': False,
                'ticket': None,
                'message': "Failed to assign vehicle to slot!",
                'ticket_id': None
            }
        
        ticket = Ticket(vehicle, slot)
        self._tickets[ticket.ticket_id] = ticket
        self._parked_vehicles[vehicle.vehicle_number] = ticket.ticket_id
        
        return {
            'success': True,
            'ticket': ticket,
            'message': f"Vehicle {vehicle.vehicle_number} parked successfully in slot {slot.slot_id}",
            'ticket_id': ticket.ticket_id
        }
    
    def unpark_vehicle(self, vehicle_number):
        """Remove a vehicle from the parking lot and calculate bill."""
        if vehicle_number not in self._parked_vehicles:
            return {
                'success': False,
                'message': f"Vehicle {vehicle_number} is not parked in {self._name}!",
                'bill_details': None,
                'ticket_details': None
            }
        
        ticket_id = self._parked_vehicles[vehicle_number]
        ticket = self._tickets[ticket_id]
        
        ticket.mark_exit()
        bill_details = ticket.calculate_bill()
        
        slot = ticket.slot
        slot.remove_vehicle()
        
        del self._parked_vehicles[vehicle_number]
        
        return {
            'success': True,
            'message': f"Vehicle {vehicle_number} unparked successfully from slot {slot.slot_id}",
            'bill_details': bill_details,
            'ticket_details': ticket.get_details()
        }
    
    def display_available_slots(self):
        """Display all available parking slots organized by type."""
        result = f"\n{'='*70}\n"
        result += f"Available Slots in {self._name}\n"
        result += f"{'='*70}\n"
        
        for vehicle_type in ['Car', 'Bike', 'Truck']:
            slots = self._slots[vehicle_type]
            available = [slot.slot_id for slot in slots if not slot.is_occupied]
            occupied = len([slot for slot in slots if slot.is_occupied])
            
            result += f"\n{vehicle_type} Slots:\n"
            result += f"  Capacity: {len(slots)} | Occupied: {occupied} | Available: {len(available)}\n"
            
            if available:
                result += f"  Available Slots: {', '.join(available)}\n"
            else:
                result += f"  Available Slots: None (Parking Full)\n"
        
        result += f"\n{'='*70}\n"
        return result
    
    def display_parked_vehicles(self):
        """Display all currently parked vehicles and their details."""
        result = f"\n{'='*70}\n"
        result += f"Parked Vehicles in {self._name}\n"
        result += f"{'='*70}\n"
        
        if not self._parked_vehicles:
            result += "No vehicles currently parked.\n"
        else:
            result += f"Total Parked: {len(self._parked_vehicles)}\n\n"
            for vehicle_number, ticket_id in self._parked_vehicles.items():
                ticket = self._tickets[ticket_id]
                result += f"Vehicle: {vehicle_number}\n"
                result += f"  Type: {ticket.vehicle.vehicle_type}\n"
                result += f"  Slot: {ticket.slot.slot_id}\n"
                result += f"  Entry Time: {ticket.entry_time.strftime('%Y-%m-%d %H:%M:%S')}\n\n"
        
        result += f"{'='*70}\n"
        return result
    
    def get_parking_lot_status(self):
        """Get comprehensive status of the parking lot."""
        total_slots = sum(len(slots) for slots in self._slots.values())
        occupied_slots = sum(len([s for s in slots if s.is_occupied]) for slots in self._slots.values())
        
        return {
            'name': self._name,
            'total_slots': total_slots,
            'occupied_slots': occupied_slots,
            'available_slots': total_slots - occupied_slots,
            'parked_vehicles': len(self._parked_vehicles),
            'usage_percentage': (occupied_slots / total_slots * 100) if total_slots > 0 else 0
        }


# ============================================================================
# MAIN CLI INTERFACE - Menu-driven application
# ============================================================================

class ParkingLotSimulator:
    """Main simulator interface providing a menu-driven CLI."""
    
    def __init__(self):
        """Initialize the parking lot simulator."""
        self.parking_lot = None
        self.running = True
    
    def display_main_menu(self):
        """Display the main menu options."""
        print("\n" + "="*70)
        print("PARKING LOT SIMULATOR - MAIN MENU".center(70))
        print("="*70)
        print("1. Initialize Parking Lot")
        print("2. Park Vehicle")
        print("3. Unpark Vehicle")
        print("4. Display Available Slots")
        print("5. Display Parked Vehicles")
        print("6. Parking Lot Status")
        print("7. Exit")
        print("="*70)
        return input("Enter your choice (1-7): ").strip()
    
    def initialize_parking_lot(self):
        """Initialize the parking lot with user-specified capacity."""
        print("\n" + "-"*70)
        print("PARKING LOT INITIALIZATION")
        print("-"*70)
        
        try:
            name = input("Enter parking lot name: ").strip()
            if not name:
                print("❌ Parking lot name cannot be empty!")
                return
            
            car_capacity = int(input("Enter number of Car slots: ").strip())
            bike_capacity = int(input("Enter number of Bike slots: ").strip())
            truck_capacity = int(input("Enter number of Truck slots: ").strip())
            
            if car_capacity < 0 or bike_capacity < 0 or truck_capacity < 0:
                print("❌ Capacities cannot be negative!")
                return
            
            if car_capacity + bike_capacity + truck_capacity == 0:
                print("❌ Parking lot must have at least 1 slot!")
                return
            
            self.parking_lot = ParkingLot(name, car_capacity, bike_capacity, truck_capacity)
            print(f"\n✓ Parking lot '{name}' initialized successfully!")
            print(f"  Total Slots: {car_capacity + bike_capacity + truck_capacity}")
            print(f"  Car: {car_capacity} | Bike: {bike_capacity} | Truck: {truck_capacity}")
        
        except ValueError:
            print("❌ Invalid input! Please enter valid numbers.")
        except Exception as e:
            print(f"❌ Error: {str(e)}")
    
    def park_vehicle(self):
        """Park a vehicle in the parking lot."""
        if not self.parking_lot:
            print("❌ Parking lot not initialized! Please initialize first.")
            return
        
        print("\n" + "-"*70)
        print("PARK VEHICLE")
        print("-"*70)
        
        try:
            vehicle_number = input("Enter vehicle number (license plate): ").strip().upper()
            
            if not vehicle_number:
                print("❌ Vehicle number cannot be empty!")
                return
            
            print("\nSelect vehicle type:")
            print("1. Car")
            print("2. Bike")
            print("3. Truck")
            
            choice = input("Enter choice (1-3): ").strip()
            
            vehicle_map = {"1": Car, "2": Bike, "3": Truck}
            
            if choice not in vehicle_map:
                print("❌ Invalid vehicle type!")
                return
            
            vehicle_class = vehicle_map[choice]
            vehicle = vehicle_class(vehicle_number)
            
            result = self.parking_lot.park_vehicle(vehicle)
            
            if result['success']:
                print(f"\n✓ {result['message']}")
                print(f"  Ticket ID: {result['ticket_id']}")
                print(f"  Entry Time: {result['ticket'].entry_time.strftime('%Y-%m-%d %H:%M:%S')}")
            else:
                print(f"\n❌ {result['message']}")
        
        except Exception as e:
            print(f"❌ Error: {str(e)}")
    
    def unpark_vehicle(self):
        """Remove a vehicle from the parking lot and display bill."""
        if not self.parking_lot:
            print("❌ Parking lot not initialized! Please initialize first.")
            return
        
        print("\n" + "-"*70)
        print("UNPARK VEHICLE")
        print("-"*70)
        
        try:
            vehicle_number = input("Enter vehicle number (license plate): ").strip().upper()
            
            if not vehicle_number:
                print("❌ Vehicle number cannot be empty!")
                return
            
            result = self.parking_lot.unpark_vehicle(vehicle_number)
            
            if result['success']:
                print(f"\n✓ {result['message']}")
                
                bill = result['bill_details']
                print("\n" + "="*70)
                print("BILL DETAILS")
                print("="*70)
                print(result['ticket_details'])
                print("-"*70)
                print(f"Parking Duration: {bill['hours']} hour(s)")
                print(f"Rate: ₹ {50}/hour | Minimum Charge: ₹ {30}")
                
                if bill['minimum_applied']:
                    print(f"Amount: ₹ {bill['amount']} (Minimum charge applied)")
                else:
                    print(f"Amount: ₹ {bill['amount']}")
                
                print("="*70)
            else:
                print(f"\n❌ {result['message']}")
        
        except Exception as e:
            print(f"❌ Error: {str(e)}")
    
    def display_available_slots(self):
        """Display all available parking slots."""
        if not self.parking_lot:
            print("❌ Parking lot not initialized! Please initialize first.")
            return
        
        print(self.parking_lot.display_available_slots())
    
    def display_parked_vehicles(self):
        """Display all currently parked vehicles."""
        if not self.parking_lot:
            print("❌ Parking lot not initialized! Please initialize first.")
            return
        
        print(self.parking_lot.display_parked_vehicles())
    
    def display_parking_lot_status(self):
        """Display comprehensive parking lot status."""
        if not self.parking_lot:
            print("❌ Parking lot not initialized! Please initialize first.")
            return
        
        status = self.parking_lot.get_parking_lot_status()
        
        print("\n" + "="*70)
        print("PARKING LOT STATUS".center(70))
        print("="*70)
        print(f"Name: {status['name']}")
        print(f"Total Slots: {status['total_slots']}")
        print(f"Occupied Slots: {status['occupied_slots']}")
        print(f"Available Slots: {status['available_slots']}")
        print(f"Currently Parked Vehicles: {status['parked_vehicles']}")
        print(f"Usage: {status['usage_percentage']:.2f}%")
        print("="*70)
    
    def run(self):
        """Run the main simulator loop."""
        print("\n" + "="*70)
        print("WELCOME TO PARKING LOT SIMULATOR".center(70))
        print("="*70)
        
        while self.running:
            choice = self.display_main_menu()
            
            if choice == "1":
                self.initialize_parking_lot()
            elif choice == "2":
                self.park_vehicle()
            elif choice == "3":
                self.unpark_vehicle()
            elif choice == "4":
                self.display_available_slots()
            elif choice == "5":
                self.display_parked_vehicles()
            elif choice == "6":
                self.display_parking_lot_status()
            elif choice == "7":
                print("\n" + "="*70)
                print("Thank you for using Parking Lot Simulator!".center(70))
                print("="*70 + "\n")
                self.running = False
            else:
                print("❌ Invalid choice! Please enter a number between 1 and 7.")


# ============================================================================
# MAIN ENTRY POINT
# ============================================================================

def main():
    """Entry point for the application."""
    simulator = ParkingLotSimulator()
    simulator.run()


if __name__ == "__main__":
    main()
