#### Creating a Dog class

class Dog:
    """A simple attempt to build an Dog class"""

    def __init__(self, name, age):
        """Initialize the name and age attributes."""
        self.name = name
        self.age = age

    def sit(self):
        """Simulate an Dog sitting based on command"""
        print(f"{self.name} is now sitting🐕‍🦺")

    def rollover(self):
        """Simulate an Dog is rolling over on its back."""
        print(f"{self.name} is rolling over")

### Making an instances of the Class

my_dog = Dog('Willie',6)

print(f"My dog's name is {my_dog.name}.")
print(f"My dog's age is {my_dog.age} years old")

my_dog2 = Dog('Jumbo',2)
print(f"My dog's name is {my_dog2.name}.")
print(f"My dog's age is {my_dog2.age} years old")

my_dog.sit()
my_dog2.sit()

my_dog.rollover()
my_dog2.rollover()

######## Restaurant Class

class Restaurant:
    """An Restaurant Class with two attributes"""

    def __init__(self, restaurant_name, cuisine_type):
        self.restaurant_name = restaurant_name
        self.cuisine_type = cuisine_type

    def describe_restaurant(self):
        print(f"This is {self.restaurant_name} which serves {self.cuisine_type} food")

    def open_restaurant(self):
        print(f"{self.restaurant_name} is now open")

res_name1 = Restaurant('North Chappatis','North Indian')
res_name2= Restaurant('WOW Momos','Tibetan')
res_name3 = Restaurant('KFC','American')

print(res_name1.restaurant_name)
print(res_name2.restaurant_name)
print(res_name3.restaurant_name)

res_name1.describe_restaurant()
res_name2.describe_restaurant()
res_name3.describe_restaurant()


res_name1.open_restaurant()
res_name2.open_restaurant()
res_name3.open_restaurant()


### Setting an default value in attribute

class Car:
    """A simple attempt to represent a car."""
    def __init__(self, make, model, year):
        """Initialize attributes to describe a car."""
        self.make = make
        self.model = model
        self.year = year
        ### Setting up an default attribute
        self.odometer_reading = 0
    def get_descriptive_name(self):
        """Return a neatly formatted descriptive name."""
        long_name = f"{self.year} {self.make} {self.model}"
        return long_name.title()
    def update_odometer(self,mileage):
        """Set the odometer reading to the given value"""
        """To avoid odometer tampering"""
        if mileage >= self.odometer_reading:
            self.odometer_reading = mileage
        else:
            print("Warning💀!, You can't roll back the odometer!")
    def increment_odometer(self, miles):
        """Add the given amount of miles to the odometer"""
        self.odometer_reading += miles

my_new_car = Car('audi', 'a4', 2019)
print(my_new_car.get_descriptive_name())

### Modifying the attribute directly.
my_new_car.odometer_reading = 55
print(my_new_car.odometer_reading)

###Modifying an Attribute’s Value Through a Method
#### Refer update_odometer method

my_new_car.update_odometer(500)
print(my_new_car.odometer_reading)

### Avoid tampering the odometer reading.
### Refer the update_odometer method

my_new_car.update_odometer(60)
print(my_new_car.odometer_reading)

### Incrementing an Attribute’s Value Through a Method
### refer increment_odometer method in Car class.

my_new_car.increment_odometer(300)

print(my_new_car.odometer_reading)


#### Login class where login attempts were captured along with reset login

class User_login:
    """Set up the login attribute with email and password"""
    def __init__(self, username, password):
        self.username = username
        self.password = password
        self.login_attempt = 0

    def increment_login_attempt(self):
        self.login_attempt +=1
    
    def reset_login(self):
        self.login_attempt = 0


user1 = User_login("nren115@gmail.com","123abc")
user1.increment_login_attempt()

print(user1.username)
print(user1.password)

print(user1.login_attempt)

user1.reset_login()

print(user1.login_attempt)



#### Inheritance in Classes

#### Small class. 

class Battery():

    def __init__(self,battery_size,watt_hour_km):
        self.battery_size = battery_size
        self.watt_hour_km = watt_hour_km

    def describe_battery(self):
        """Print the size of the battery"""
        print(f"This car has a {self.battery_size}-KWh battery")
    def current_range(self):
        range_km = round(((self.battery_size*1000)/self.watt_hour_km),2)
        print(f"The current range is {range_km} KM")


class ElectricCar(Car):
    
    """
    Represents an Subset of Cars.
    
    """
    def __init__(self, make, model,year,battery_size,watt_hour_km):
        """Initialize the parent class"""
        super().__init__(make,model,year)

        ### Adding additional attribute to the child class
        # self.battery_size = 80
        self.battery = Battery(battery_size,watt_hour_km)

    # def describe_battery(self):
    #     """Print the size of the battery"""
    #     print(f"This car has a {self.battery_size}-KWh battery")


    

my_byd = ElectricCar('byd','seal','2024',80,150)
print(my_byd.get_descriptive_name())
# my_byd.describe_battery()



### Overriding Methods from the Parent Class

### We can use the same method again in child class and it will override.

# Inheritance as attributes

#### Refer the Battery Class

# my_byd.battery.describe_battery(80,140

my_byd.battery.describe_battery()
my_byd.battery.current_range()

my_mercedes = ElectricCar('Mercedes','EQC','2022',65,150)
my_mercedes.battery.describe_battery()
my_mercedes.battery.current_range()


### We can save the class Battery and Car, Electric car in separate file and import

#### Eg. car.py >>> from car import Car
#### Eg. car.py >>> from car import Battery

### Eg. car.py >>> from car import Car, Battery

### Importing an entire module. import car

### Imporing all class from a module
#### from module_name import *