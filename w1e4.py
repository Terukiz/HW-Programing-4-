class Car:

    def __init__(self, maker, model, year):
        self.maker = maker
        self.model = model
        self.year = year
        self._odometer = 0

    def get_d_names(self):
        long_name = f"{self.maker} {self.model} {self.year}"
        return long_name.title()

    def read_odometer(self):
        print(f"This car has {self._odometer} km on it!")

    
    def update_odometer(self, km):
        if km >= self._odometer:
            self._odometer = km
        else:
            print("You can't roll back an odometer.")
    
    def increment_odemeter(self, km):
        if km >= 0:
            self._odometer += km
        else:
            print("You can't roll back an odometer.")

my_new_car = Car('Honda', 'Civic', '2020')
my_new_car.update_odometer(67)
my_new_car.read_odometer()
my_new_car.increment_odemeter(67)
my_new_car.read_odometer()

# If “.increment_odometer()” give negative number,It mean the input * -1 > self._odometers (roll back)