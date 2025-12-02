### Tuples were immutable lists

constants = (9.8,3.14)
print(constants[0])
print(constants[1])

# constants[0] = 10.1

### If our tuples have one value
my_t = (3,)

for constant in constants:
    print(constant)

constants_list = list(constants)

print(constants_list)

constants_list[1] = 273

constants = tuple(constants_list)

print(constants)