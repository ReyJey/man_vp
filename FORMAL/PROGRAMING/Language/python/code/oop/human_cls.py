# class Human:

#     def __init__(self, gender: str,
#                  age: int,
#                  weight: int,
#                  race: str):

#         self.gender = gender
#         self.age = age
#         self.weight = weight
#         self.race = race


# human = Human(f"gender {input()}",
#               f"age {input()}",
#               f"weight {input()}",
#               f"race {input()}")

# print(human.gender + "\n"
#       + human.age + "\n"
#       + human.weight + "\n"
#       + human.race)


class Human:

    def __init__(self, gender: str,
                 age: int,
                 weight: int,
                 race: str):

        self.gender = gender
        self.age = age
        self.weight = weight
        self.race = race


human = Human({input(f"gender")},
              {input(f"age")},
              {input(f"weight")},
              {input(f"race")})

print(human.gender)
