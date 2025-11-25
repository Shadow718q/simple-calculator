# Simple Calculator Project

def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        return "Error: Cannot divide by zero!"
    return a / b

def clear():
    print("\n--- Calculator Cleared ---\n")

def get_number(prompt):
    while True:
        value = input(prompt)
        if value.replace('.', '', 1).isdigit() or \
           (value.startswith('-') and value[1:].replace('.', '', 1).isdigit()):
            return float(value)
        else:
            print("Invalid input! Please enter a valid number.")

def calculator():
    while True:
        print("\n===== SIMPLE CALCULATOR =====")
        print("1. Addition (+)")
        print("2. Subtraction (-)")
        print("3. Multiplication (*)")
        print("4. Division (/)")
        print("5. Clear")
        print("6. Exit")

        choice = input("Choose an option (1-6): ")

        if choice in ["1", "2", "3", "4"]:
            num1 = get_number("Enter first number: ")
            num2 = get_number("Enter second number: ")

            if choice == "1":
                result = add(num1, num2)
                print("Result:", result)
            elif choice == "2":
                result = subtract(num1, num2)
                print("Result:", result)
            elif choice == "3":
                result = multiply(num1, num2)
                print("Result:", result)
            elif choice == "4":
                result = divide(num1, num2)
                print("Result:", result)

        elif choice == "5":
            clear()

        elif choice == "6":
            print("Exiting calculator... Goodbye!")
            break

        else:
            print("Invalid choice! Please enter a number between 1 and 6.")


# Run the calculator
calculator()
