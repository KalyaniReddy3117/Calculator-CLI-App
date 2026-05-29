def addition(a,b):
    return a+b

def subtraction(a,b):
    return a-b

def multiplication(a,b):
    return a*b

def division(a,b):
    if b==0:
        return "Error! Division by zero is not allowed."
    return a/b


# Main program loop
print("\n       Simple Calculator      ")
print("1.Addition (+)")
print("2.Subtraction (-)")
print("3.Multiplication (*)")
print("4.Division (/)")
print("5.Exit")
while True:
    

    choice=input("Enter your choice (1-5): ")

    # Exit condition
    if choice=="5":
        print("Calculator closed.")
        break

    # Validate operation choice
    if choice not in ["1","2","3","4"]:
        print("Invalid choice! Please try again.")
        continue

    # Taking user input
    try:
        num1=float(input("Enter first number: "))
        num2=float(input("Enter second number: "))
    except ValueError:
        print("Invalid input! Please enter numbers only.")
        continue

    # Perform operations
    if choice=="1":
        result=addition(num1,num2)
        print("Result:", result)

    elif choice=="2":
        result=subtraction(num1,num2)
        print("Result:",result)

    elif choice=="3":
        result=multiplication(num1,num2)
        print("Result:",result)

    elif choice=="4":
        result=division(num1,num2)
        print("Result:",result)