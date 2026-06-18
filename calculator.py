num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))
result = input("Enter your choice: + , - , * , / ")
match result:
    case "+":
        print("sum of two numbers: ",num1+num2)
    case "-":
        print("subtract of two numbers: ",num1-num2)
    case "*":
        print("multiplication of two numbers: ",num1*num2)
    case"/":
        print("division of two numbers: ",num1/num2)
    case _:
        print("Invalid input")