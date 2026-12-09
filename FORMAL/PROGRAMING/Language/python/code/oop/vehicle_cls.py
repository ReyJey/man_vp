

# BUILDING

# Empty class №1
class Vehicle:
    pass


print(Vehicle)
###


# Empty class №2
class Vehicle:
    pass


print(Vehicle())  # Запис в памʼять
###


# self дає доступ до елементів класу
class Vehicle:

    def drive(self) -> None:
        print("A vehicle is driving")


vehicle = Vehicle()
vehicle.drive()
###


# Константа і доступ до неї за допомогую self
class Vehicle:

    PLATE_NUMBER = "AA0000AA"

    def drive(self) -> None:
        print(f"A vehicle is driving whith plate number {self.PLATE_NUMBER}")


vehicle = Vehicle()
vehicle.drive()
###


# Порівняння обʼєктів
class Vehicle:

    PLATE_NUMBER = "AA0000AA"

    def drive(self) -> None:
        print(f"A vehicle is driving whith plate number {self.PLATE_NUMBER}")


vehicle = Vehicle()
vehicle_two = Vehicle()
vehicle.drive()
vehicle_two.drive()

print(vehicle == vehicle_two, vehicle, vehicle_two)
###


# Dunder __init__
class Vehicle:

    def __init__(self, plate_number: str):
        self.plate_number = plate_number

    def drive(self) -> None:
        print(f"A vehicle is driving whith plate number {self.plate_number}")


vehicle = Vehicle("AA0000AA")
vehicle_two = Vehicle("AA1111AA")
vehicle.drive()
vehicle_two.drive()
###


###
class Vehicle:

    def __init__(self, plate_number: str, gas_tank: int = 10):
        self.plate_number = plate_number
        self.gas_tank = gas_tank

    def drive(self) -> None:
        print(
            f"A vehicle is driving whith plate number {self.plate_number, self.gas_tank}")


vehicle = Vehicle("AA0000AA")
vehicle_two = Vehicle("AA1111AA", gas_tank=15)
vehicle.drive()
vehicle_two.drive()
###
