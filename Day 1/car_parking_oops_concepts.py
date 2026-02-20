# Vehicle class
class Vehicle:
    def __init__(self, car_name):
        self.car_name = car_name


# ParkingSlot class
class ParkingSlot:
    def __init__(self, total_slots):
        self.total_slots = total_slots
        self.slots = [None] * total_slots

    def park(self, vehicle):
        for i in range(self.total_slots):
            if self.slots[i] is None:   
                self.slots[i] = vehicle
                print(f"Vehicle {vehicle.car_name} parked in Slot {i+1}")
                return
        print("Parking Full!")

    def remove(self, car_name):
        for i in range(self.total_slots):
            if self.slots[i] is not None and self.slots[i].car_name == car_name:
                print(f"Vehicle {car_name} removed from Slot {i+1}")
                self.slots[i] = None   
                return
        print("Vehicle not found!")

    def display(self):
        print("\nParking Status:")
        for i in range(self.total_slots):
            if self.slots[i] is None:
                print(f"Slot {i+1}: Free")
            else:
                print(f"Slot {i+1}: {self.slots[i].car_name}")


parking = ParkingSlot(5)

v1 = Vehicle("Tesla")
v2 = Vehicle("BMW")
v3 = Vehicle("Audi")
v4 = Vehicle("rolls")
v5 = Vehicle("toyota")

parking.park(v1)
parking.park(v2)
parking.park(v3)
parking.park(v4)

parking.remove("Audi")

parking.park(v5)

parking.display()