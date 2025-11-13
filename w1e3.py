class Car:

    def __init__(self, maker, model, year):
        self.maker = maker
        self.model = model
        self.year = year
        self.odometer = 0
        self._odometer_private = 0

    def get_d_names(self):
        long_name = f"{self.maker} {self.model} {self.year}"
        return long_name.title()

    def read_odometer(self):
        print(f"This car has {self.odometer} km on it!")

    def read_odometer_private(self):
        print(f"This car has {self._odometer_private} km on it!")
    
    def update_odometer(self, km):
        if km >= self.odometer:
            self.odometer = km
        else:
            print("You can't roll back an odometer.")

    def update_odometer_private(self, km):
        if km >= self._odometer_private:
            self._odometer_private = km
        else:
            print("You can't roll back an odometer.")

my_new_car = Car('Honda', 'Civic', '2020')
my_new_car.odometer = 25 # Direct
my_new_car.read_odometer()
my_new_car.update_odometer(67) # Method
my_new_car.update_odometer_private(67) #Method
my_new_car.read_odometer()
my_new_car.read_odometer_private()