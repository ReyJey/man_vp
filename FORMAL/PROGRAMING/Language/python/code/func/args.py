# !!! *args

def my_function(*kids):  # Приймає список елементів і пакує їх в Tuple
    print("The youngest child is " + kids[2])


my_function("Emil", "Tobias", "Linus")


#


def pass_user(*args):  # Запаковується в Tuple
    for arguments in args:
        print(arguments)


passs = ("Admin", 1234, "qwerty")

pass_user(*passs)  # Tuple розпаковується
