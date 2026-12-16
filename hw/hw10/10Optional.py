class Ball(object):
    def __init__(self, ball_type="regular"):
        self.ball_type = ball_type
    
    def ball_type(self):
        print(self.ball_type)


import random

class Ghost(object):
    def __init__(self):
        self.color = random.choice(["white", "yellow", "purple", "red"])
        

def God():
    return [Man(), Woman()]
    
class Human:
  pass


class Man(Human):
  pass


class Woman(Human):
  pass

class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age
    
    @property
    def info(self):
        return f"{self.name}s age is {self.age}"

import math

class Sphere(object):
    def __init__(self, radius, mass):
        self.radius = radius
        self.mass = mass
    
    def get_radius(self):
        return self.radius
    
    def get_mass(self):
        return self.mass
    
    def get_volume(self):
        return round((4 / 3) * math.pi * (self.radius**3), 5)
    
    def get_surface_area(self): 
        return round(4 * math.pi * (self.radius**2), 5)
    
    def get_density(self):
        volume = (4 / 3) * math.pi * (self.radius**3)
        return round(self.mass / volume, 5)

def class_name_changer(cls, new_name):
    if not new_name or not new_name[0].isupper() or not new_name.isalnum():
        raise Exception("Invalid class name")
    
    cls.__name__ = new_name

