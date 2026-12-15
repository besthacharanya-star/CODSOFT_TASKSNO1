
# CodSoft Internship - Task 2
# Simple Calculator

def addition(a, b):
    return a + b

def subtraction(a, b):
    return a - b

def multiplication(a, b):
    return a * b

def division(a, b):
    if b == 0:
        return "Error! Cannot divide by zero."
    return a / b


def calculator():

    print("==============================")
    print("       SIMPLE CALCULATOR")
    print("==============================")

    num1 = float(input("Enter first number: "))
    num2 = float(input("Enter second number: "))

    print("\nSelect an operation:")
    print("1. Addition (+)")
    print("2. Subtraction (-)")
    print("3. Multiplication (*)")
    print("4. Division (/)")

    choice = input("\nEnter your choice (1-4): ")

    if choice == "1":
        result = addition(num1, num2)

    elif choice == "2":
        result = subtraction(num1, num2)

    elif choice == "3":
        result = multiplication(num1, num2)

    elif choice == "4":
        result = division(num1, num2)

    else:
        print("Invalid choice! Please select 1 to 4.")
        return

    print("\nResult:", result)


if __name__ == "__main__":
    calculator()
