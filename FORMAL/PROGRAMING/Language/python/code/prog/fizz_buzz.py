

n = int(input('Enter "n" number: '))
while (n < 1):                              # check for a negative number
    print("Try another number")
    n = int(input('Enter "n" number: '))
answers = []
for i in range(1, n+1):
    if i % 3 == 0 and i % 5 == 0:
        answers.insert(i, 'FizzBuzz')
    elif i % 3 == 0:
        answers.insert(i, 'Fizz')
    elif i % 5 == 0:
        answers.insert(i, 'Buzz')
    else:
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
