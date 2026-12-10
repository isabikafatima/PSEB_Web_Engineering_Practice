# Inheritance: Child class uses Parent class features
class Animal:
    def eat(self):
        print("Animal is eating")

class Cat(Animal):
    def meow(self):
        print("Meow!")

my_cat = Cat()
my_cat.eat()
my_cat.meow()
