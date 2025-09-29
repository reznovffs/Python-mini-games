operator = input("Please choose of the followning operators (+ - * / )")

num1 = float(input("Enter you first number: "))
num2 = float(input("enter your second number: "))

if operator == '+':
    result = num1 + num2
    print(round(result))
elif operator == '-':
    result = num1 + num2
    print(round(result))
elif operator == '*':
    result = num1 - num2
    print(round(result))
elif operator == '/':
    result = num1 / num2
    print(round(result))
else:
    print(f'{operator} is not a valid operator please enter a valid one')
