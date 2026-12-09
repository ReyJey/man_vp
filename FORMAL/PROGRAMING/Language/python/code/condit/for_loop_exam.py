# SIMPLE LIST REWRITIN
# OUTPUTS WORDS WITH ONLY A LETTER 'a'
# ITERATION IN LOWER CASE


# !!! SIMPLT LIST REWRITING
# Classic
fruits = ["apple", "banana", "cherry", "kiwi", "mango"]
newlist = []

for x in fruits:
    newlist.append(x)

print(newlist)


# Comprehension
fruits = ["apple", "banana", "cherry", "kiwi", "mango"]
newlist = [x for x in fruits]
print(newlist)
#
#


# !!! OUTPUTS WORDS WITH ONLY A LETTER 'a'
# Classic
fruits = ["apple", "banana", "cherry", "kiwi", "mango"]
newlist = []

for x in fruits:
    if "a" in x:
        newlist.append(x)

print(newlist)

# Comprehension
fruits = ["apple", "banana", "cherry", "kiwi", "mango"]
newlist = [x for x in fruits if "a" in x]
print(newlist)
#
#


# !!! ITERATION IN LOWER CASE
# Classic
traffic_lights = ["Red", "Yellow", "Green"]
newlist = []

for x in traffic_lights:
    y = x.lower()
    newlist.append(y)

print(newlist)


# Classic
traffic_lights = ["Red", "Yellow", "Green"]
newlist = []

for x in traffic_lights:
    newlist.append(x.lower())

print(newlist)


# Comprehension
traffic_lights = ["Red", "Yellow", "Green"]
list_comprehension = [item.lower() for item in traffic_lights]
print(list_comprehension)
#
#

# Комбінація з тернарними операторами
a = 1
b = 1
# результат зберігається в змінній result
result = "a equals b" if a == b else "a not equals b"
