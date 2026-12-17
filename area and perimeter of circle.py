class Circle:
    def __init__(self, radius):
        self.radius=radius

    def area(self):
        return 3.14 *(self.radius**2)

    def perimeter(self):
        return 2*3.14*self.radius

radius = int(input("Enter the radius"))
my_circle=Circle(radius)
print("the are of the circle is:", my_circle.area())
print("the perimeter of the circle is:", my_circle.perimeter())