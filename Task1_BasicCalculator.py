def addition(num1, num2):
    return num1 + num2
def subtraction(num1, num2):
    return num1 - num2  
def multiplication(num1, num2):
    return num1 * num2
def division(num1, num2):
    if num2 != 0:
        return num1 / num2
    else:
        return "Error: Division by zero is not allowed."
num1=float(input("Enter first number: "))
num2=float(input("Enter second number: "))
print("press 1 for addition \npress 1 for addition \npress 2 for subtraction \npress 3 for multiplication \npress 4 for division")
choice=int(input("Enter your choice: "))
if choice==1:
    print("Addition is: ", num1 + num2)
elif choice==2:
    print("Subtraction is: ", num1 - num2)
elif choice==3:
    print("Multiplication is: ", num1 * num2)
elif choice==4:
    if num2 != 0:
        print("Division is: ", num1 / num2)
    else:
        print("Error: Division by zero is not allowed.")