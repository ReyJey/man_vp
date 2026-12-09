
x = 'Hello World'
y = {1: 'a', 2: 'b'}

# Output: True
print('W' in x)

# Output: True
print('hello' not in x)

# Output: True
print(1 in y)

# Output: False
print('б' in y)
# -------------


# Оператор in перевіряє в list чи є там введені нами діні.
user = ["Admin", "Neo", 'Lord']

if input("What's you name? ") in user:
    print("Successful")
