"""class Animal:
    def speak(self):
        print("Animals making sound")
class dog(Animal):
    def speak(self):
        print("Bow! Bow!..")
class cat(Animal):
    def speak(self):
        print("Meow! Meow!..")
dog = Dog()
cat = Cat()
dog.speak()
cat.speak()"""

class Animal:
    def _init_(self, name):
        self.name = name
    def speak(self):
        return "Some generic animal sound"
class Dog(Animal):
    def speak(self):
        return f"{self.name} says: Woof! Woof!"
dog = Dog("Buddy")
animals = [dog]
for animal in animals:
    print(animal.speak())