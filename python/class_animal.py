class Animal:
    def speaking(self):
        print("Animals making sound")
class dog(Animal):
    def speaking(self):
        print("Bow! Bow!..")
class cat(Animal):
    def speaking(self):
        print("Meow! Meow!..")
dog = Dog()
cat = Cat()
dog.speaking()
cat.speaking()
