"""Task 1: polygon and rectangle classes with area calculation."""


class Polygon:
    """Polygon defined by the lengths of its sides."""

    def __init__(self, *sides):
        """Store the side lengths."""
        self.sides = sides

    def perimeter(self):
        """Return the sum of all sides."""
        return sum(self.sides)


class Rectangle(Polygon):
    """Rectangle defined by its width and height."""

    def __init__(self, width, height):
        """Initialize the four sides through the parent class."""
        super().__init__(width, height, width, height)
        self.width = width
        self.height = height

    def area(self):
        """Return the area of the rectangle."""
        return self.width * self.height


if __name__ == "__main__":
    rectangle = Rectangle(4, 6)
    print(f"Area: {rectangle.area()}")
    print(f"Perimeter: {rectangle.perimeter()}")
