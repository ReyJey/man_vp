from typing import Any


def division(a: int, b: int) -> int:
    if b == 0:
        print("b can't be 0, please choose another value")
        return 0

    return a // b


print(division(15, 5))
print(division(20, 4))
print(division(100, 2))
print(division(a=100, b=0))
print(division(b=2, a=400))
print(division(1, 3))
print(division("a", "b"))
