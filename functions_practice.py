### Defining a Function

# def greet_user():
#     """Display the simple Greeting.!!!"""
#     print("Hello")

# greet_user()


#### Passing information to an Function

def greet_user(username):
    """Display the simple Greeting.!!!"""
    print(f"Hello, {username.title()}")

greet_user("Robin")

### Arguments and Parameters

### Arguments -- We send the information to the function. Eg. greet_user("Robin")

### Parameter -- The piece of information the function needs to do the job. Eg. greet_user("username")


### Types of Arguments

### 1. Positional Arguments

def describe_pet(animal_type, pet_name):
    print(f"\nI have a {animal_type}")
    print(f"My {animal_type}'s name is {pet_name}")

describe_pet("hamster","peter")
describe_pet('dog','tommy')

## Wrong order of arguments

describe_pet('tommy','dog')


## 2. Keyword argument
### Direct assocaition of parameter and argument

describe_pet(animal_type = 'cat',pet_name='Meow')

### Note
### Default Values
### def describe_pet(pet_name,animal_type='dog')


## Return Values

def get_formatted_name(first_name, last_name):
    full_name = f"{first_name} {last_name}"
    return full_name.title()

musician = get_formatted_name(first_name = 'Elvis',last_name = 'Presley')
print(musician)

### Making an Argument Optional

def get_formatted_name(first_name, last_name, middle_name=''):
    if middle_name:
        full_name = f"{first_name} {middle_name} {last_name}"
    else:
        full_name = f"{first_name} {last_name}"
    return full_name.title()

musician = get_formatted_name('jimi','hendrix')
print(musician)
musician = get_formatted_name('john','hooker','lee')
print(musician)


### Returning a Dictionary

def build_person(first_name, last_name):
    person = {'first': first_name, 'last': last_name}
    return person

musician = build_person('jimi','hendrix')
print(musician)

def transformers(clan_name, transformer_name):
    transformer = {'name': transformer_name, 'clan': clan_name}
    return transformer

character_name = transformers('Decepticon', 'Blackout')
print(f"I am {character_name['name']} from {character_name['clan']}")


### Using an function with while loop

def get_formatted_name(first_name, last_name):
    """Return a full name, neatly formatted."""
    full_name = f"{first_name} {last_name}"
    return full_name.title()

while True:
    print("\nPlease tell me your name:")
    print("(enter 'q' to quit any time)")
    f_name = input("First name: ")
    if f_name == 'q':
        break
    l_name = input("Last name: ")
    if l_name == 'q':
        break
    
    formatted_name = get_formatted_name(f_name, l_name)
    print(f"\nHello, {formatted_name}")


#### Passing a List

def greet_users(names):
    """Print a simple greeting to each user in the list."""
    for name in names:
        msg = f"Hello, {name.title()}!"
        print(msg)

    
usernames = ['hannah', 'ty', 'margot']
greet_users(usernames)


### Modifying the list

# Start with some designs that need to be printed.

unprinted_designs = ['phone case', 'robot pendant', 'dodecahedron']
completed_models = []

# Simulate printing each designs, until none are left.
# Move each design to the completed_models after printing.

while unprinted_designs:
    current_design = unprinted_designs.pop()
    print(f"Printing model: {current_design}")
    completed_models.append(current_design)

### Display all completed models

print("\nThe following models have been printed:")
for completed_model in completed_models:
    print(completed_model)


def print_models(unprinted_designs, completed_models):
    """
    Simulate printing each design, until none are left.
    Move each design to completed_models after printing.
    """
    while unprinted_designs:
        current_design = unprinted_designs.pop()
        print(f"Printing model: {current_design}")
        completed_models.append(current_design)


def show_completed_models(completed_models):
    """Show all the models that were printed."""
    print("\nThe following models have been printed:")
    for completed_model in completed_models:
        print(completed_model)


unprinted_designs = ['phone case', 'robot pendant', 'dodecahedron']
completed_models = []
print_models(unprinted_designs, completed_models)
show_completed_models(completed_models)


### Passing an Arbitary Number of Arguments

def make_pizza(*toppings):
    """Print the list of toppings that have been requested."""
    print(toppings)

make_pizza('pepperoni')
make_pizza('mushrooms','green peppers','extra cheese')


##### Mixing Positional and Arbitary Arguments


# def make_pizza(size, *toppings):

#     """Summarize the pizza we are about to make."""
#     print(f"\nMaking a {size} - inch pizza with the following toppings:")
#     for topping in toppings:
#         print(f"- {topping}")


# make_pizza(16, 'pepperoni')
# make_pizza(12, 'mushrooms', 'green peppers', 'extra cheese')


### Using Arbitary Keyword Arguments

def build_profile(first, last, **user_info):
    """Build a dictionary containing everything we know about a user."""
    user_info['first_name'] = first
    user_info['last_name'] = last
    return user_info

user_profile = build_profile('albert', 'einstein',
                             location = 'princeton',
                             field = 'physics')

print(user_profile)


#### Sandwiches

def make_sandwiches(sub_size, *toppings):
    print(f"Making the size {sub_size} with the following toppings ")
    for topping in toppings:
        print(f"- {topping}")

make_sandwiches(6, 'olives','pepperoni','panneer')

#### Importing the function module
import pizza
# or
# from pizza import make_pizza 
# or
# from pizza import make_pizza as mp
## or to import all functions
### from pizza import *
pizza.make_pizza(12, 'pepperoni', 'onions')



#### Using a Function with a while loop

def get_formatted_name(first_name, last_name):
    """Return a full name, neatly formatted."""
    full_name = f"{first_name} {last_name}"
    return full_name.title()

while True:
    print("\nPlease Enter the name:")
    print("(enter 'q' at any time to exit)")
    f_name = input("First name:")
    if f_name == 'q':
        break
    
    l_name = input("Last name:")
    if l_name == 'q':
        break
    
formatted_name = get_formatted_name(f_name, l_name)
print(f"\nHello, {formatted_name}")

def city_names(cityname, countryname):
    return (f'"{cityname}, {countryname}"')

while True:
    print("\nPlease enter the city and country name")
    print("\nPlease enter q to exit")
    cityname = input("Enter the city: ")
    if cityname == 'q':
        break
    countryname = input("Enter the country: ")
    if countryname == 'q':
        break
    getcityname = city_names(cityname,countryname)
    print(f"\n {getcityname}")


## Passing a list

def greet_users(names):
    """Print simple greeting to each user in the list."""
    for name in names:
        msg = f"Hello, {name.title()}!"
        print(msg)

usernames = ['hannah','ty','margot']
greet_users(usernames)

