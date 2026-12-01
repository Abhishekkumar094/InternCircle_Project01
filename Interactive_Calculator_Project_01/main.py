
# Project 01: Interactive Calculator & Unit Converter

# Function for taking valid numeric input
def get_number(message):
    while True:
        try:
            return float(input(message))
        except ValueError:
            print("Invalid input! Please enter a valid number.")


# Basic Calculator
def calculator():
    print("\n--- CALCULATOR ---")
    print("1. Addition (+)")
    print("2. Subtraction (-)")
    print("3. Multiplication (*)")
    print("4. Division (/)")

    choice = input("Choose operation: ")

    if choice not in ["1", "2", "3", "4"]:
        print("Invalid operation!")
        return

    num1 = get_number("Enter first number: ")
    num2 = get_number("Enter second number: ")

    if choice == "1":
        print("Result:", num1 + num2)

    elif choice == "2":
        print("Result:", num1 - num2)

    elif choice == "3":
        print("Result:", num1 * num2)

    elif choice == "4":
        if num2 == 0:
            print("Error: Cannot divide by zero!")
        else:
            print("Result:", num1 / num2)


# Unit Converter
def unit_converter():
    print("\n--- UNIT CONVERTER ---")
    print("1. Kilometers to Miles")
    print("2. Celsius to Fahrenheit")

    choice = input("Choose conversion: ")

    if choice not in ["1", "2"]:
        print("Invalid conversion choice!")
        return

    value = get_number("Enter value: ")

    if choice == "1":
        miles = value * 0.621371
        print("Miles:", round(miles, 2))

    elif choice == "2":
        fahrenheit = (value * 9 / 5) + 32
        print("Fahrenheit:", round(fahrenheit, 2))


# Main Menu
def main():
    while True:
        print("\n==============================")
        print(" INTERACTIVE CALCULATOR")
        print("       & CONVERTER")
        print("==============================")
        print("1. Calculator")
        print("2. Unit Converter")
        print("3. Quit")

        choice = input("Enter your choice: ")

        if choice == "1":
            calculator()

        elif choice == "2":
            unit_converter()

        elif choice == "3":
            print("Thank you for using the program!")
            break

        else:
            print("Invalid choice! Please select 1, 2 or 3.")


# Start Program
if __name__ == "__main__":
    main()
