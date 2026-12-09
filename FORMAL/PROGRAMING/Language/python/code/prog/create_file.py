import csv
import sys


FILE_NAME = "lesson4_result.csv"
SEPARATOR = ","
INBUILT_COMMANDS = ("save", "quit")

user_inputs = []


while (keyboard_input := input("Please type something: ")) not in INBUILT_COMMANDS:
    user_inputs.append(keyboard_input)

match keyboard_input:
    case "save":
        csv_file = open(FILE_NAME, "w")
        print(f"Writing the result to the file {csv_file.name}")
        csv_file.write(SEPARATOR.join(user_inputs))
        csv_file.close()
    case "quit":
        print("Bye bye!")
        sys.exit(0)

with open(FILE_NAME, "a") as appended_file:
    appended_file.writelines("\n" + "a,b,c")

try:
    with open(FILE_NAME + "111", "r") as my_new_created_file:
        text_file = my_new_created_file.read()

    print(text_file)
except Exception as err:
    print(err)

# 12 - Дані з input перевіряються на присутність опер. not in і одночасно
#      записуються в keyboard_input.
# 13 - Якщо True: дані з keyboard_input передаються list user_inputs
