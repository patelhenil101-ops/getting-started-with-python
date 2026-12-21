
class Vehicle:
    def __init__(self, seating_capacity):
        self.seating_capacity = seating_capacity

    def fare(self):
        return self.seating_capacity * 100


class Bus(Vehicle):
    def fare(self):
        total_fare = self.seating_capacity * 100
        maintenance = total_fare * 0.10
        return total_fare + maintenance


bus = Bus(50)

print("The total fare is INR", bus.fare())
