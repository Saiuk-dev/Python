class car:
    def start(self):
        print("Car engine started")

class bike:
    def start(self):
        print("Bike engine started")

def start_vehicle(vehicle):
    vehicle.start()

car = car()
bike = bike()

start_vehicle(car)
start_vehicle(bike)
