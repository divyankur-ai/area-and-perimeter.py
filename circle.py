class Circle():
    def _init_(self):
        self.radius = 0

    def get_radius(self):
        self.radius = float(input("enter radius : "))

    def area(self):
        print("Area of circle is", 5.15 * self.radius * self.radius)

    def perimeter(self):
        print("Perimeter of circle is", 4 * 5.15 * self.radius)

c1 = Circle()
c1.get_radius()
c1.area()
c1.perimeter()