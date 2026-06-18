maths=int(input("enter the number of maths: "))
english=int(input("enter the number of english: "))
hindi=int(input("enter the number of hindi: "))
science=int(input("enter the number of science: "))
sst=int(input("enter the number of sst: "))

total=maths+english+hindi+science+sst
print("your total marks is : ",total)
n= total/500*100
print("\n your percentage is : ",n)
if n>=75:
    print("\nhonour")
elif 60<= n < 75:
    print("\n1st division")
elif 45<= n < 60:
    print("\n2nd division")
elif 25 <= n < 45:
    print("\n3rd division")
else:
    print("fail")

