alien_0 = {'color':'green','points':5}

print(alien_0['color'])
print(alien_0['points'])

alien_0['x_position']= 0
alien_0['y_position'] = 25

print(alien_0)

### Modifying the value in dictionary

alien_0['color'] = 'pink'

print(f"the color of the alien is {alien_0['color']}")

### Complexing the Dictionary

alien_0 = {'x_position': 0, 'y_position': 25, 'speed': 'medium'}
print(f"Original position: {alien_0['x_position']}")

# Move the alient to the right
# Determine how far to move the alien based on its current speed

if alien_0['speed'] == 'slow':
    x_increment = 1
elif alien_0['speed'] == 'medium':
    x_increment = 2
else:
    # This must be fast alien
    x_increment = 3

# The new position is the old position plus the increment

alien_0['x_position'] = alien_0['x_position'] + x_increment

print(f"New Position: {alien_0['x_position']}")

# Removing Key-Value pairs

alien_1 = {'color':'blue','points':10}
print(alien_1)

del alien_1['points']
print(alien_1)

favorite_languages = {
    'jen': 'python',
    'sarah': 'c',
    'edward': 'ruby',
    'phil': 'python'
}

print(favorite_languages)


### Using get to access values

alien_2 = {'color': 'violet', 'speed': 80}

point_value = alien_2.get('points','No point value assigned')

print(point_value)

#### Looping through the Dictionaries

user_0 = {
    'username' : 'efermi',
    'first': 'enrico',
    'last' : 'fermi'
}

for key, value in user_0.items():
    print(f"\nKey: {key}")
    print(f"\nValue: {value}")

print(favorite_languages)

for name, language in favorite_languages.items():
    print(f"{name.title()}'s favorite language is {language.title()}")


### Looping through all keys

for name in favorite_languages.keys():
    print(name.title())


### Looping through dictionary in particular order

for name in sorted(favorite_languages.keys()):
    print(f"{name.title()}, thank you taking the poll")

for language in favorite_languages.values():
    print(language.title())


### Nesting 

alien_0 = {'color': 'green','points': 5}   
alien_1 = {'color': 'yellow','points': 10}
alien_2 = {'color': 'red', 'points': 15}

aliens = [alien_0, alien_1, alien_2]

for alien in aliens:
    print(alien)



### Making an empty list for storing aliens.

aliens = []

for alien_number in range(30):
    new_alien = {'color':'green','points':5, 'speed':'slow'}
    aliens.append(new_alien)

### Make first 3 aliens to yellow, medium speed and 10 points

for alien in aliens[0:3]:
    if alien['color'] == 'green':
        alien['color'] = 'yellow'
        alien['speed'] = 'medium'
        alien['points'] = 10




## Show the first 5 aliens

for alien in aliens[0:5]:
    print(alien)

print("...")

# Show how many aliens have been created

print(f"Total number of aliens: {len(aliens)}")


### A list in the dictionary

## Store information about a pizza being ordered

pizza = {
    'crust': ['thick','thin','extra thin'],
    'toppings': ['mushrooms', 'extra cheese'],
}

## Summarize the order

print(f"Your ordered a {pizza['crust']}-crust pizza" 
      " with the following toppings:")

for topping in pizza['toppings']:
    print("\t" + topping)


### Dictionary in Dictionary

users = {
    'aeinstein':{
        'first':'albert',
        'last': 'einstein',
        'location': 'princeton'
    },

    'mcurie': {
        'first': 'marie',
        'last': 'curie',
        'location': 'paris'
    }
}

for username,user_info in users.items():
    print(f"\nUsername: {username}")
    full_name = f"{user_info['first']} {user_info['last']}"
    location = f"{user_info['location']}"

    print(f"\tFull name: {full_name.title()}")
    print(f"\tLocation: {location.title()}")

