# A transport company manages different vehicles. Create a base class Vehicle with attributes like brand and speed. Create derived classes Car and Bike that inherit from Vehicle and display their details.
class Vehicle:
    def __init__(self, brand, speed):
        self.brand = brand
        self.speed = speed


class Car(Vehicle):
    def display_details(self):
        print(f"Car {self.brand} | {self.speed} km/h")


class Bike(Vehicle):
    def display_details(self):
        print(f"Bike {self.brand} | {self.speed} km/h")


Car("Toyota", 120).display_details()
Bike("Honda", 90).display_details()
