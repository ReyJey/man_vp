
# CREATE
my_list = []  # empty

my_num_list = [1, 2, 3, ]  # numbers

my_str_list = ['a', 'b', 'c', ]  # strings


# ACCESS
print(my_num_list)  # full output
print(my_str_list)  # full output
print(my_str_list[1])  # element-by-element output
print(my_str_list[-1])  # the last element output


# DICT INTO LIST
students: list[dict] = [
    {
        "student_id": 1,
        "first_name": "Arthur",
        "last_name": "Pendragon",
        "total_mark": 420,
    },
    {
        "student_id": 2,
        "first_name": "Guinevere",
        "last_name": None,
        "total_mark": 301
    },
    {
        "student_id": 3,
        "first_name": "Morgan",
        "last_name": "le Fay",
        "total_mark": 520
    },
]

print(students[0]["last_name"])  # uptput


# GENERATE LIST
numbers = list(range(1, 6))
print(numbers)
