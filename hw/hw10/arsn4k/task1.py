class Polygon:
    def __init__(self, number_of_sides: int):
        self.number_of_sides = number_of_sides
        self.sides = []

    def input_sides(self):
        self.sides.clear()
        for i in range(1, self.number_of_sides + 1):
            try:
                user_input = float(input(f"Enter side {i}: "))
                if user_input > 0:
                    self.sides.append(user_input)
                else:
                    print("Side has to be greater than zero")
                    break
            except ValueError:
                print("Error during entering")
                break

    def display_sides(self):
        if len(self.sides) == self.number_of_sides:
            for i in range(self.number_of_sides):
                print(f"Side {i + 1} is {self.sides[i]}")
        else:
            pass
            #print("Error occured during displaying the sides")

class Rectangle(Polygon):
    def __init__(self, number_of_sides: int = 2):
        super().__init__(number_of_sides)

    def calculate_square(self):
        if len(self.sides) == self.number_of_sides:
            side_a, side_b = self.sides
            area = side_a * side_b
            print(f"The area of the rectangle is {area}")
        else:
            pass

if __name__ == "__main__":
    rect = Rectangle()
    rect.input_sides()
    rect.display_sides()
    rect.calculate_square()

