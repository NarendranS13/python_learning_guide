cars = ['bmw','audi','zeekr','geely']

for car in cars:
    if car == 'bmw':
        print(car.upper())
    else:
        print(car.title())

requested_toppings = ['mushrooms','onions','pineapple']
if 'mushrooms' in requested_toppings:
    print(True)
else:
    print(False)

#### if-elif-else chain

print('\nTell your age and I will tell whether will allow or not')

age = 19

if (age < 4):
    print("Entry is free")
elif (age >= 4 and age < 18):
    print("Pay 25 USD Dollars")
elif (age>18):
    print("Pay 40 USD")
else:
    print("invalid age")


#### Multiple Lists

available_toppings = ['mushrooms','olives','green peppers','pepperoni','pineapple','extra cheese']

requested_toppings = ['mushrooms','french fries','extra cheese']

for requested_topping in requested_toppings:
    if requested_topping in available_toppings:
        print(f"Adding {requested_topping}.")
    else:
        print(f"Sorry we don't have {requested_topping}.")
    
print('\nFinished making your Pizza!😃')