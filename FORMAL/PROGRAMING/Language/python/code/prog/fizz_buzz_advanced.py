

n = int(input('Enter "n" number: '))
while (n < 1):
    print("Try another number")
    n = int(input('Enter "n" number: '))
answers = list()

for i in list(range(1, n+1)):
    match i:  # python3.10
        case i if (i % 3 == 0 and i % 5 == 0): answers.insert(i, 'FizzBuzz')
        case i if (i % 3 == 0): answers.insert(i, 'Fizz')
        case i if (i % 5 == 0): answers.insert(i, 'Buzz')
        case _:
            answers.insert(i, i)

fizz = answers.count("Fizz")
buzz = answers.count("Buzz")
fizz_buzz = answers.count("FizzBuzz")
rest = len(answers) - (fizz + buzz + fizz_buzz)

str = f'Fizz is {fizz} \nBuzz is {buzz} \nFizzBuzz is {fizz_buzz} \nNumbers count is {rest}'

while answers:
    answer = answers.pop()
    print(answer)

print(f'\nStatistic \n{str}')
