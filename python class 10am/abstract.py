'''from abc import ABC,abstractmethod
class Animal(ABC):
    @abstractmethod
    def sound(self):
        pass
class Dog(Animal):
    def sound(self):
        return "Bark"
class Cat(Animal):
    def sound(self):
        return "mowo"
d=Dog()
c=Cat()
print(d.sound())
print(c.sound())'''
from abc import ABC,abstractmethod
class vehicle(ABC):
    @abstractmethod
    def starts(self):
        pass
class car(vehicle):
    def starts(self):
        return "car is roadway"
class boat(vehicle):
    def starts(self):
        return  "waterway"
class aerplane(vehicle):
    def starts(self):
        return "airways"
c=car()
b=boat()
a=aerplane()
print(c.starts())
print(b.starts())
print(a.starts())