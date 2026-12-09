# BASIC
# SLICE STRINGS
# SPLIT STRINGS
# JOIN
# INTERPOLATION
#


# BASIC
a = "qwe"
b = "rty"

multi = "-"

print(a + b)
print(multi * 10)
# END BASIC


# SLICE STRINGS
example_string = "We are learning python!"

print(example_string[0:6])
print(example_string[-1:-6:-1])
print(example_string[::-1])
# END SLICE STRINGS


# SPLIT STRINGS
example_string = "We are learning python!"
print(example_string.split(" "))
# END SPLIT STRINGS


# JOIN
my_list = ["1", "2", "3", ]
x = ", ".join(my_list)

print(x)


my_list = ["1", "2", "3", ]
sep = " - "
x = sep.join(my_list)

print(x)


print(", ".join(["1", "2", "3", ]))
# END JOIN


# INTERPOLATION
nickname = 'Neo'
greeting = f'Welcome {nickname}'
print(greeting)
# END INTERPOLATION
