def add(a,b):
    return a+b
def subtract(a,b):
    return a-b
def multiply(a,b):
    return a*b
def divide(a,b):
    if b == 0:
        return "Error: Division by 0"
    return a/b
while True:
    print("Select and opperation \n1.Add\n2.Subtraction\n3.Multiplication\n4.Division\n5.Exit")
    choice = input("Enter choice 1/2/3/4/5 here:")
    if choice == "5":
        print("Exiting the calculator")
        break
    elif choice == "1":
        Number1=float(input("Enter first number:"))
        Number2=float(input("Enter second number:"))
        result = add(Number1,Number2)
        print(f"{Number1} + {Number2} = {result}")
    elif choice == "2":
        Number1=float(input("Enter first number:"))
        Number2=float(input("Enter second number:"))
        result = subtract(Number1,Number2)
        print(f"{Number1} - {Number2} = {result}")
    elif choice == "3":
        Number1=float(input("Enter first number:"))
        Number2=float(input("Enter second number:"))
        result = multiply(Number1,Number2)
        print(f"{Number1} * {Number2} = {result}")
    elif choice == "4":
        Number1=float(input("Enter first number:"))
        Number2=float(input("Enter second number:"))
        result = divide(Number1,Number2)
        print(f"{Number1} / {Number2} = {result}")
    else:
        print("Invalid")