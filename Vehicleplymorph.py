from abc import ABC, abstractmethod

class Car(ABC):
    @abstractmethod
    def fuel_type(self):
        pass

    @abstractmethod
    def max_speed(self):
        pass
class BMW(Car):
    def fuel_type(self):
        return "Diesel"

    def max_speed(self):
        return "250 km/h"
class Ferrari(Car):
    def fuel_type(self):
        return "Petrol"

    def max_speed(self):
        return "350 km/h"
def describe_car(car_object):
    print(f"Fuel Type: {car_object.fuel_type()}")
    print(f"Max Speed: {car_object.max_speed()}")
    print("-" * 20)
my_bmw = BMW()
my_ferrari = Ferrari()
print("BMW Stats")
describe_car(my_bmw)

print("Ferrari Stats")
describe_car(my_ferrari)