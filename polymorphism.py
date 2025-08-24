class Vehicle:
    def move(self):
        print("The vehicle is moving ")

class Car(Vehicle):
    def move(self):
        print("Driving ")

class Plane(Vehicle):
    def move(self):
        print("Flying ")

class Boat(Vehicle):
    def move(self):
        print("Sailing ")

# polymorphism Demo
vehicles = [Car(), Plane(), Boat()]

for v in vehicles:
    v.move()
