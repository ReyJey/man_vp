
# WALRUS ASSIGNMENT

# Simple
print(num := 15)

num = 15
print(num)


# While - input()
# повертає значення для перевірки умови і присвоює значення змінній одночасно
while (value := input('Please enter something: ') != ''):
    print('Nice!')


value = input('Please enter something: ')
while value != '':
    print('Nice!')
    value = input('Please enter something: ')
