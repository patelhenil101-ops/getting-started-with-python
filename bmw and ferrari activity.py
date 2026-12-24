class BMW:
    def fuel_type(self):
        print("Petrol")

    def max_speed(self):
        print("250 km/h")


class Ferrari:
    def fuel_type(self):
        print("Petrol")

    def max_speed(self):
        print("340 km/h")


car1 = BMW()
car2 = Ferrari()

car1.fuel_type()
car1.max_speed()

car2.fuel_type()
car2.max_speed()