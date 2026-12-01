class Polygon:
    def __init__(self, no_of_sides):
        self.n = no_of_sides


class Rectangle(Polygon):
    def __init__(self, length, width):
        super().__init__(4)
        self.length = length
        self.width = width

    def findArea(self):
        return self.length * self.width


rectangle = Rectangle(5, 3)

print("Area of rectangle:", rectangle.findArea())
