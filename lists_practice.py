bicycle = ['trek','cannondale','redline','specialized']
# print(bicycle)

## Accessing List Elements

print(bicycle[0])
print(bicycle[0].title())

## Reverse Index

print(bicycle[-1].lower())


car_brand = ['Audi','BMW','Volvo']
car_model = ['RS5','M5 Competition','XC90']
friends_name = ['Ambani','Adani','Jindal']

for i in range(0,len(car_model)):
    print(f"My friend {friends_name[i]} have an {car_model[i]} from {car_brand[i]}")

## Changing, Adding and Removing Elements

motorcycles = ["Honda","Yamaha","Suzuki"]

motorcycles[0] = "aprilla"

print(motorcycles)


motorcycles.append("KTM")
print(motorcycles)

aircraft_manufacturer = []

aircraft_manufacturer.append("Airbus")
aircraft_manufacturer.append("Boeing")
aircraft_manufacturer.append("Embraer")

print(aircraft_manufacturer)


# Inserting Elements

aircraft_manufacturer.insert(1, "United Aircraft Corporation")
print(aircraft_manufacturer)


## Deleting an item in an list
del aircraft_manufacturer[1]
print(aircraft_manufacturer)

## Pop() Method

# print(motorcycles)
popped_motorcycles = motorcycles.pop()
print(motorcycles)
print(popped_motorcycles)

first_owned = motorcycles.pop(0)

print(f"The first motorcycle I owned was a {first_owned.title()}")

motorcycles.append("KTM")

## Try it yourself

guests = ['trump','modi','xi','putin']

for i in range(0,len(guests)):
    print(f"Welcome Mr.{guests[i]} to the 69th Razzie Awards")

not_able_to_attend = guests.pop()

print(f"Mr.{not_able_to_attend} could not able to attend the show")


for i in range(0,len(guests)):
    print(f"Welcome Mr.{guests[i]} to the 69th Razzie Awards")

guests.insert(0,"Macron")
guests.insert(1,"Meloni")
guests.append("Zelensky")

for i in range(0,len(guests)):
    print(f"Welcome Mr.{guests[i]} to the 69th Razzie Awards")

print("\nWe can only invite 2 folks")

for i in range(0,3):
    popped_guests = guests.pop()
    print(f"Sorry Mr.{popped_guests} you are not invited")

for i in range(0,len(guests)):
    print(f"Welcome Mr.{guests[i]} to the 69th Razzie Awards")


del guests[:]



print(guests)
print(len(guests))



### Organizing an list

cars = ['bmw','subaru','chery','tata','avatr']


### Sort function in both forward, reverse.
# cars.sort()
# print(cars)

# cars.sort(reverse=True)
# print(cars)



## Sorted functionality will sort the list by creating an copy. 
## Original Functionality will still present.
# print('Here is the original list:')
# print(cars)

# print('\nHere is the sorted list\n')
# print(sorted(cars))


### Reverse priting

# print(cars.reverse())
cars.reverse()
print(cars)



#### Working with Lists

### Looping

magicians = ['alice','david','carolina']
for magician in magicians:
    print(f"{magician.title()}, that was a good trick!")

print("Thank you everyone, that was an neat trick🤝")


### Indexing using numbers

numbers = list(range(1,6))
print(numbers)

even_numbers = list(range(2,15,2))
print(even_numbers)

squares = []
for value in range(1,11):
    square = value**2
    squares.append(square)

print(squares)

digits = []
for value in range(1,11):
    digits.append(value)

print(min(digits))
print(max(digits))
print(sum(digits))


#### List Comprehensions

### Printing square using List comprehensions.

squares = [value**2 for value in range(1,11)]
print(squares)

#### Printing cube root

# cubes = [value ** 3 for value in range(1,11)]
# print(cubes)

# odd_number = [value % 2 != 0 for value in range(1,22)]
# print(odd_number)


### Working with Part of list
### Slicing the list

players = ["gill","karun nair","jaiswal","pant","bumrah","sai sudharsan"]
print(len(players))

print(players[0:3])
print(players[-4:-1])
print(players[3:])
# print(players[-3:])

### Select players at even position
print(players[:6:2])


### Looping through an Slice

for player in players[:3]:
    print(player.title())

#### Copying the list

my_foods = ['pizza','falafel','carrot_cake']
friend_foods = my_foods[:]

print("My favorite foods are:")
print(my_foods)

print("\nMy friend's favorite foods are:")
print(friend_foods)

### Verify whether they are separate lists or not

my_foods.append("choco lava cake")
friend_foods.append("Oreo milk shake")

print(my_foods)
print(friend_foods)