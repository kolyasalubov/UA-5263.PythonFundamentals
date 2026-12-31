import math


def calculate_rectangle_area(length: float, width: float):
    """
    This function calculates the area of a rectangle and
    rounds the value to two decimal places
    """
    return round(length * width, 2)


def calculate_triangle_area(side: float, height: float):
    """
    This function calculates the area of a triangle and
    rounds the value to two decimal places
    """
    return round(0.5 * side * height, 2)


def calculate_circle_area(radius: float):
    """
       This function calculates the area of a circle and
    rounds the value to two decimal places
       """
    return round(math.pi * radius ** 2, 2)


def main():
    """
    This function calculates the area of a given shape.
    Which shape will you choose?
    """
    print("To calculate the area of a rectangle, type 1")
    print("To calculate the area of a triangle, type 2")
    print("To calculate the area of a circle, type 3")
    user_choice = input().strip()
    try:
        if user_choice == '1':
            length = float(input("Enter the length of the rectangle: "))
            width = float(input("Enter the width of the rectangle: "))
            area = calculate_rectangle_area(length, width)
            print(f"The area of the rectangle is: {area}")
        elif user_choice == '2':
            side = float(input("Enter the base of the triangle: "))
            height = float(input("Enter the height of the triangle: "))
            area = calculate_triangle_area(side, height)
            print(f"The area of the triangle is: {area}")
        elif user_choice == '3':
            radius = float(input("Enter the radius of the circle: "))
            area = calculate_circle_area(radius)
            print(f"The area of the circle is: {area}")

        else:
            print("Invalid choice")
    except ValueError:
        print("Invalid input. Please enter a number.")


if __name__ == "__main__":
    main()
