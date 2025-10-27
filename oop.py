### 1. Инкапсуляция
class Person:
    def __init__(self):
        self.__age: int = 0

    def set_age(self, age: int):
        if age < 0:
            print("Возраст не может быть отрицательным")
        else:
            self.__age = age

    def get_age(self):
        return self.__age


p = Person()
p.set_age(25)
print(p.get_age())
print("---------------------")


### 2. Наследование
class Animal:
    def __init__(self, name: str):
        self.name = name

    def speak(self):
        return "I am an animal"


class Dog(Animal):
    def speak(self):
        return "Woof"


class Cat(Animal):
    def speak(self):
        return "Meow"


dog = Dog("Buddy")
cat = Cat("Kitty")
print(dog.name, dog.speak())
print(cat.name, cat.speak())
print("---------------------")


### 3. Полиморфизм
class Vehicle:
    def move(self):
        return "Vehicle is moving"


class Car(Vehicle):
    def move(self):
        return "Car is driving"


class Bicycle(Vehicle):
    def move(self):
        return "Bicycle is pedaling"


def move(vehicle):
    return vehicle.move()


car = Car()
bike = Bicycle()
print(move(car))
print(move(bike))
print("---------------------")

### 4. Абстракция
from abc import ABC, abstractmethod
import math # думаю очень сильно облегчит мне жизнь, не успеваю ато..
# а так он нужен для числа Пи что бы узнать радиус (можно было бы записать 3.14 но думаю так будет лучше)

class Shape(ABC):
    @abstractmethod
    def area(self):
        pass


class Rectangle(Shape):
    def __init__(self, width: float, height: float):
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height


class Circle(Shape):
    def __init__(self, radius: float):
        self.radius = radius

    def area(self):
        return math.pi * self.radius * self.radius


rect = Rectangle(10, 5)
circle = Circle(7)

print(rect.area())  # использую float для точности
print(circle.area())  # можно было бы использовать целое значение и округлить в int, но думаю что так будет точнее
