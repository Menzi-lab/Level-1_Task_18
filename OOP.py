
# Task 18: Object oriented programming

class Car:
    def __init__(self, make, model, year):
        self.make = make
        self.model = model
        self.year = year

    def get_description(self):
        return f"{self.year} {self.make} {self.model}"

    def start_engine(self):
        return "The engine is now running."

    def stop_engine(self):
        return "The engine has been turned off."

my_car = Car("Toyota", "Corolla", 2020)
print(my_car.get_description())  # Output: 2020 Toyota Corolla
print(my_car.start_engine())     # Output: The engine is now running.
print(my_car.stop_engine())      # Output: The engine has been turned off.