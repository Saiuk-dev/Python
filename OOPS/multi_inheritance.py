class animal:
    def eat(self):
        print("The animal is eating")

    def sleep(self):
        print("The animal is sleeping")

class prey(animal):
    def flee(self):
        print("This animal is fleeing")

class predator(animal):
    def hunt(self):
        print("This animal is Hunting")

class Rabbit(prey):
    pass

class Hawk(predator):
    pass

class Fish(prey,predator):
    pass

rabbit = Rabbit()
hawk = Hawk()
fish = Fish()

fish.flee()
fish.hunt()
fish.sleep()
fish.eat()