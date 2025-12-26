class Vehicle:
    def __init__(self, vehicle_id, model, price_per_day):
        self.vehicle_id = vehicle_id
        self.model = model
        self.price_per_day = price_per_day

    def show_vehicle(self):
        print("\n===== VEHICLE DETAILS =====")
        print(f"Vehicle ID      : {self.vehicle_id}")
        print(f"Model           : {self.model}")
        print(f"Price Per Day   : ₹{self.price_per_day}")

# Derived Class 1 (Car)
class Car(Vehicle):
    def __init__(self, vehicle_id, model, price_per_day, seating_capacity):
        super().__init__(vehicle_id, model, price_per_day)
        self.seating_capacity = seating_capacity
    def show_vehicle(self):
        super().show_vehicle()
        print(f"Seating Capacity: {self.seating_capacity} persons")
# Derived Class 2 (Bike)
class Bike(Vehicle):
    def __init__(self, vehicle_id, model, price_per_day, engine_cc):
        super().__init__(vehicle_id, model, price_per_day)
        self.engine_cc = engine_cc
    def show_vehicle(self):
        super().show_vehicle()
        print(f"Engine CC       : {self.engine_cc} cc")
print("==== VEHICLE RENTAL SYSTEM ====")
print("1. Car")
print("2. Bike")
choice = int(input("Select Vehicle (1/2): "))
if choice == 1:
    obj = Car("CAR101", "Maruti Swift", 1200, 5)
elif choice == 2:
    obj = Bike("BIK201", "Royal Enfield", 800, 350)
else:
    print("Invalid choice!")
    exit()
# Display selected vehicle
obj.show_vehicle()
days = int(input("\nEnter number of rental days: "))
total_rent = obj.price_per_day * days
print("\n===== RENT SUMMARY =====")
print(f"Total Rent for {days} day(s) : ₹{total_rent}")
print("==========================")