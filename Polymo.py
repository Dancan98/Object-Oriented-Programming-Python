class Vehicle:
    def move(self):
        pass  # Abstract method (can be left empty or raise NotImplementedError)

class Car(Vehicle):
    def move(self):
        print("Driving 🚗")

class Plane(Vehicle):
    def move(self):
        print("Flying ✈️")

class Boat(Vehicle):
    def move(self):
        print("Sailing ⛵")

# Polymorphic behavior: same method, different actions
vehicles = [Car(), Plane(), Boat()]

for v in vehicles:
    v.move()
