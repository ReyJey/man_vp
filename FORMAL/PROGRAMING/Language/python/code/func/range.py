
# str(value + 1) дозволяе розпочати послідовність з 1
for value in range(3):
    print('Iteration #' + str(value + 1))


# GENERATE EVEN
even_numbers = list(range(2, 11, 2))
print(even_numbers)


# GENERATE A NUMBER SQUARE
squares = []

for value in range(1, 11):
    square = value**2
    squares.append(square)

print(squares)


# Refactor
squares = []
for value in range(1, 11):
    squares.append(value**2)
print(squares)


# GENETARE LIST
numbers = list(range(1, 6))
print(numbers)
