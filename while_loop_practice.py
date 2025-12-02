current_number = 1
while current_number <= 5:
    print(current_number)
    current_number += 1


#### Letting the user choose when to quit

prompt = "\nTell me something, and I will repeat it back to you:"
prompt += "\nEnter 'quit' to end the program."

message = ""

# while message != 'quit':
#     message = input(prompt)
#     print(message)


## Narendran Take

uber_search_box = "\nPlease tell me the location.."

uber_search_box += "\nSearching for "

search_key = ""

location = {
    "place1": {
        "name": "Chennai",
        "price": 1000,
    },
    "place2": {
        "name": "Pondichery",
        "price": 2000,
    },
    "place3": {
        "name": "Bangalore",
        "price": 1500,
    },
    "place4": {
        "name": "Hyderabad",
        "price": 1800,
    },
    "place5": {
        "name": "Coimbatore",
        "price": 1200,
    },
    "place6": {
        "name": "Madurai",
        "price": 1100,
    },
    "place7": {
        "name": "Mysore",
        "price": 1600,
    },
}


# print(location)


while search_key != 'quit':
    search_key = input(uber_search_box).strip()

    if search_key.lower() == 'quit':
        print("Exiting...")
        break

    found = False

    for place in location.values():
        if place['name'].lower() == search_key.lower():
            print(f"Yes, We serve {search_key} and the price is ${place['price']}")
            found = True
            break
        # else:
        #     print(f"Sorry, we are not servicing {search_key} currently")

    if not found:
        print(f"❌Sorry, we are not servicing {search_key} currently")


## Using an Flag

prompt = "\nTell me something, and I will repeat it back to you:"
prompt += "\nEnter 'quit' to end the program. "

active = True
while active:
    message = input(prompt)

    if message == 'quit':
        active = False
    else:
        print(message)

#### Using continue in a loop

current_number = 0

while current_number < 10:
    current_number += 1
    if current_number % 2 == 0:
        continue

    print(current_number)



#### Pizza toppings


prompt = "Welcome to classic Pizza🙏"
prompt += "Please enter the toppings: "

user_request = True

while user_request:
    order = input(prompt)

    if order == 'quit':
        user_request = False
    else:
        print(f"You have added {order}")


#### Using a while loop with Lists and Dictionaries

uncomfirmed_users = ['alice','tom','candace']
confirmed_users = []

while uncomfirmed_users:
    current_user = uncomfirmed_users.pop()

    print(f"Verifying user: {current_user.title()}")
    confirmed_users.append(current_user)

print("\nThe Following users have been confirmed:")
for confirmed_user in confirmed_users:
    print(confirmed_user.title())




###Polling response

responses = {}

# Set a flag to indicate the polling is active
polling_active = True

while polling_active:
    ## Prompt the Person name and response
    name = input("\nWhat is your name? ")
    response = input("Which is the tallest mountain in the world?")

    # Store the response in dictionary
    responses[name] = response

    # Find out if anyone else is going to take the poll
    repeat = input("Would anyone like to give another answer (yes/no) ")
    if repeat.lower() == 'no':
        polling_active = False
    

# Polling is complete. Show the results

print("\n.......Poll Results.......")

for name, response in responses.items():
    print(f"{name} answered the tallest mountain is {response}.")