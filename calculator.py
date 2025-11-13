# calculator.py
# Simple Command-Line Calculator

def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    # handle division by zero
    if b == 0:
        raise ZeroDivisionError("Cannot divide by zero.")
    return a / b

def get_number(prompt):
    """Ask the user for a number and keep asking until they provide a valid float."""
    while True:
        value = input(prompt).strip()
        try:
            # allow integers and decimals
            number = float(value)
            return number
        except ValueError:
            print("That's not a valid number. Please enter a number like 3 or 4.5.")

def show_menu():
    print("\n--- Simple Calculator ---")
    print("Choose an operation:")
    print("1) Add (+)")
    print("2) Subtract (-)")
    print("3) Multiply (*)")
    print("4) Divide (/)")
    print("5) Exit")

def main():
    while True:
        show_menu()
        choice = input("Enter choice (1/2/3/4/5): ").strip()

        if choice == '5' or choice.lower() == 'exit':
            print("Goodbye! 👋")
            break

        if choice not in {'1', '2', '3', '4'}:
            print("Invalid choice. Please choose 1, 2, 3, 4 or 5.")

            continue

        # get two numbers from the user
        num1 = get_number("Enter first number: ")
        num2 = get_number("Enter second number: ")

        try:
            if choice == '1':
                result = add(num1, num2)
                op_symbol = '+'
            elif choice == '2':
                result = subtract(num1, num2)
                op_symbol = '-'
            elif choice == '3':
                result = multiply(num1, num2)
                op_symbol = '*'
            elif choice == '4':
                result = divide(num1, num2)
                op_symbol = '/'
            else:
                # should not reach here because of earlier check
                print("Unknown operation.")
                continue

            # If result is an integer value like 4.0, show as 4
            if result == int(result):
                result_display = int(result)
            else:
                result_display = result

            print(f"\nResult: {num1} {op_symbol} {num2} = {result_display}")
        except ZeroDivisionError as e:
            print("Error:", e)
        except Exception as e:
            print("An unexpected error occurred:", e)

if __name__ == "__main__":
    main()

