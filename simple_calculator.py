a,b=map(int,input().split())
operation=input()
if operation == "+":
    print(a+b)
elif operation == "-":
    print(a-b)
elif operation == "*":
    print(a*b)
elif operation == "/":
    print(a/b)
else:
    print("Invalid operation")
