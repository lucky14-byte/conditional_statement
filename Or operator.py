n=int(input("Enter a number: "))
match n:
    case 1|2|3|4|5:
        print(" week days")
    case 6|7:
        print("weekend")
    case _:
        print("Invalid input")