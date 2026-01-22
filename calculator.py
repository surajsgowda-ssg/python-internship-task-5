# Task 5: Functions & Modular Programming
# Calculator Program

def add(a, b=0):
    """Returns the addition of two numbers"""
    return a + b

def subtract(a, b=0):
    """Returns the subtraction of two numbers"""
    return a - b

def multiply(a, b=1):
    """Returns the multiplication of two numbers"""
    return a * b

def divide(a, b=1):
    """Returns the division of two numbers"""
    if b == 0:
        return "Error: Division by zero is not allowed"
    return a / b


def calculator():
    """Main function to run calculator based on user choice"""
    print("Simple Calculator")
    print("1. Add")
    print("2. Subtract")
    print("3. Multiply")
    print("4. Divide")

    choice = input("Enter your choice (1-4): ")

    try:
        num1 = float(input("Enter first number: "))
        num2 = float(input("Enter second number: "))

        if choice == '1':
            print("Result:", add(num1, num2))

        elif choice == '2':
            print("Result:", subtract(num1, num2))

        elif choice == '3':
            print("Result:", multiply(num1, num2))

        elif choice == '4':
            print("Result:", divide(num1, num2))

        else:
            print("Invalid choice")

    except ValueError:
        print("Invalid input! Please enter numeric values only.")


# Program execution starts here
calculator()
