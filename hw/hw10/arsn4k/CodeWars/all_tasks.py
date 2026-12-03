# Regular Ball Super Ball
class Ball(object):
    def __init__(self, ball_type="regular"):
        self.ball_type = ball_type

# Color Ghost
import random
class Ghost(object):
    colors = ["white", "yellow", "purple", "red"]
    def __init__(self):
        self.color = random.choice(self.colors)

# Basic subclasses - Adam and Eve
class Human:
    pass

class Man(Human):
    pass

class Woman(Human):
    pass

def God():
    return [Man(), Woman()]

# Classy Classes
class Person:
    def __init__(self, name: str, age: int):
        self.name = name
        self.age = age
    
    @property
    def info(self):
        return f"{self.name}s age is {self.age}"


# Building Spheres
from math import pi
class Sphere(object):
    def __init__(self, radius, mass):
        self.radius = radius
        self.mass = mass
        self.diameter = radius * 2
    
    def get_radius(self):
        return self.radius
    
    def get_mass(self):
        return self.mass
    
    def get_volume(self):
        volume = 1/6 * pi * pow(self.diameter, 3)
        return round(volume, 5)
    
    def get_surface_area(self):
        return round(pi * pow(self.diameter, 2), 5)
    
    def get_density(self):
        density = (6 * self.mass) / (pi * pow(self.diameter, 3))
        return round(density, 5)

ball = Sphere(2,50)

# Python's Dynamic Classes #1
import re
class Car:
    pass

def class_name_changer(cls, new_name):
    if re.fullmatch(r"[A-Z][a-zA-Z0-9]*", new_name):
        cls.__name__ = new_name
    else:
        raise ValueError()
class_name_changer(Car, "UsefulClass")

