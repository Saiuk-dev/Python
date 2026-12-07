class Animal:
    def __init__(self,name):
        self.name = name
        self.is_alive = True

    def eat(self):
        print(f"{self.name} is eating")

    def sleep(self):
        print(f"{self.name} is sleeping")

class dog(Animal):
    def speak(self):
        print("WOOF WOOF")

class cat(Animal):
    def speak(self):
            print("MEOW MEOW")

class rat(Animal):
    def speak(self):
            print("SQEEK SQEEK")

dog = dog("Scooby")
cat = cat("Garfield")
rat = rat("Peter")

print(dog.name)
print(dog.is_alive)
cat.eat()
cat.sleep()
rat.speak()
cat.speak()