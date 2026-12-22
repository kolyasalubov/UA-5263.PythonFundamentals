"""Solutions to the CodeWars OOP katas."""

import math
import random


# Regular Ball Super Ball
class Ball(object):
    """Ball with a specific type."""

    def __init__(self, ball_type="regular"):
        """Store the ball type."""
        self.ball_type = ball_type


# Color Ghost
class Ghost(object):
    """Ghost that gets a random color when created."""

    def __init__(self):
        """Assign a random color to the ghost."""
        self.color = random.choice(["white", "yellow", "purple", "red"])


# Basic subclasses - Adam and Eve
class Human:
    """Base class for all humans."""


class Man(Human):
    """Human subclass representing a man."""


class Woman(Human):
    """Human subclass representing a woman."""


def God():
    """Return a list with a Man and a Woman instance."""
    return [Man(), Woman()]


# Classy Classes
class Person:
    """Person with a name and an age."""

    def __init__(self, name, age):
        """Store the person's name and age."""
        self.name = name
        self.age = age

    @property
    def info(self):
        """Return a formatted string with the name and age."""
        return f"{self.name}s age is {self.age}"


# Building Spheres (7 kyu)
class Sphere(object):
    """Sphere defined by its radius and mass."""

    def __init__(self, radius, mass):
        """Store the radius and mass."""
        self.radius = radius
        self.mass = mass

    def get_radius(self):
        """Return the radius."""
        return self.radius

    def get_mass(self):
        """Return the mass."""
        return self.mass

    def get_volume(self):
        """Return the volume rounded to 5 decimal places."""
        return round(4 / 3 * math.pi * self.radius ** 3, 5)

    def get_surface_area(self):
        """Return the surface area rounded to 5 decimal places."""
        return round(4 * math.pi * self.radius ** 2, 5)

    def get_density(self):
        """Return the density rounded to 5 decimal places."""
        return round(self.mass / (4 / 3 * math.pi * self.radius ** 3), 5)


# Python's Dynamic Classes #1 (7 kyu)
def class_name_changer(cls, new_name):
    """Change the class name or raise ValueError if the name is invalid."""
    if not (new_name.isascii() and new_name.isalnum() and new_name[0].isupper()):
        raise ValueError("Invalid class name")
    cls.__name__ = new_name
