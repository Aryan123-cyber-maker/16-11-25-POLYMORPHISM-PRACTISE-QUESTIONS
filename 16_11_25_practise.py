class Animal:
    def eat(self):
        print("Animal eats food")

class Cow:
    def eat(self):
        print("Cow eats grass")

class Lion:
    def eat(self):
        print("Lion eats meat")

def feed_animal(animal):
    animal.eat()

feed_animal(Lion())
feed_animal(Cow())
