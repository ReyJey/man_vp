import os
import sys

FILE_NAME = "lesson4_result.txt"

my_current_path = os.getcwd().split(os.sep)
if os.name == "posix":
    my_current_path.remove("")

try:
    with open(FILE_NAME, "w") as my_file:
        i = 0
        while i < len(my_current_path):
            my_file.write(i * "---" + my_current_path[i]+"\n")
            i += 1

except Exception as err:
    print(err)
