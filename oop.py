class Person:
    def __init__(self):
        self.__age = 0  # приватный атрибут

    def set_age(self, age):
        if age < 0:
            print("Ошибка: введите корректный возраст")
        else:
            self.__age = age

    def get_age(self):
        return self.__age


p = Person()
p.set_age(36)
print(p.get_age())


class Animal:
    def __init__(self, name):
        self.name = name

    def speak(self):
        return "I am an animal"

class Dog(Animal):
    def speak(self):
        return "Woof"

class Cat(Animal):
    def speak(self):
        return "Meaw"



if __name__ == "__main__":
    dog = Dog("Buddy")
    cat = Cat("Kitty")

    print(dog.name, dog.speak())
    print(cat.name, cat.speak())






class Vehicle:
        def move(self):
            return "vehicle is moving"


class Car(Vehicle):
        def move(self):
            return "Car is Driving"


class Bicycle(Vehicle):
        def move(self):
            return "Bicycle is Pedaling"

def move(vehicle):
     return vehicle.move()

if __name__ == "__main__":
    car = Car()
    bike = Bicycle()

    print(move(car))
    print(move(bike))



from abc import ABC, abstractmethod


class Shape(ABC):
    @abstractmethod
    def area(self):
        pass


class Rectangle(Shape):
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height


class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return 3.14 * self.radius * self.radius


rect = Rectangle(10, 5)
circle = Circle(7)

print(rect.area())
print(int(circle.area()))