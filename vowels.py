n=input("enter the char : ")
match n:
    case "a"|"e"|"i"|"o"|"u":
        print("vowel : ",n)
    case _:
        print("not a vowel")