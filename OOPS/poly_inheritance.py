#Method Overriding
class animal:
    def speak(self):
        print("Animal Makes a sound")

class dog(animal):
    def speak(self):
        print("Dog Barks")

class cat(animal):
    def speak(self):
        print("Cat meows")

cat = cat()
dog = dog()

dog.speak()
cat.speak()