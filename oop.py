class Person:
    def __init__(self, name):
        self.name = name
        self.__age = 0

    def get_age(self):
        return self.__age

    def set_age(self, age):
        if age >= 0:
            self.__age = age
            print(f"Возраст {self.name}: {age}")
        else:
            print(f"Ошибка: Возраст не может быть отрицательным!")

p = Person("Нурс")
p.set_age(25)
print(p.get_age())
p.set_age(-5)
print("-"*100)


class Animal:
    def __init__(self, name):
        self.name = name
    @classmethod
    def speak(cls):
        return f"i'm a animal"
class Dog(Animal):
    def __init__(self, name):
        super().__init__(name)
    @classmethod
    def speak(cls):
        return f"Woof"
class Cat(Animal):
    def __init__(self, name):
        super().__init__(name)
    @classmethod
    def speak(cls):
        return f"Meow"
dog = Dog ("ак дош")
print(dog.name, "делает", dog.speak())
print("-"*100)

class Vehicle:
    def move(self):
        return f"Vehicle is moving"

class Car(Vehicle):
    def move(self):
        return f"Car is driving"

class Bicycle(Vehicle):
    def move(self):
        return f"Bicycle is pedaling"
def move(vehicle):
    return vehicle.move()
car = Car()
bicycle = Bicycle()
print(move(car))
print(move(bicycle))
print("-"*100)
from abc import ABC, abstractmethod
class Shape (ABC):
    @abstractmethod
    def area(self):
        pass
class Rectangle(Shape):
    def __init__(self, height, width):
        self.height = height
        self.width = width
    def area(self):
        return self.height * self.width

class Circle(Shape):
    def __init__(self, radius):
       self.radius = radius
    def area(self):
        return 3.14 * (self.radius ** 2)

rectangle = Rectangle(100, 200)
circle = Circle(50)
print(rectangle.area())
print(circle.area())
