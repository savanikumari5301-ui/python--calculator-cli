def add(x, y):
    """Returns the sum of x and y"""
    return x + y

def subtract(x, y):
    """Returns the difference of x and y"""
    return x - y

def multiply(x, y):
    """Returns the product of x and y"""
    return x * y

def divide(x, y):
    """Returns the quotient of x and y, handles division by zero"""
    if y == 0:
        return "Error! Division by zero is not allowed."
    return x / y

def main():
    while True:
        print("\n=== CLI Calculator App ===")
        print("1. Addition (+)")
        print("2. Subtraction (-)")
        print("3. Multiplication (*)")
        print("4. Division (/)")
        print("5. Exit")
        
        # Take user choice for the operation
        choice = input("\nEnter choice (1-5): ").strip()
        
        # Check if the user wants to exit
        if choice == '5':
            print("Exiting the calculator. Goodbye!")
            break
            
        # Validate operation choice
        if choice in ('1', '2', '3', '4'):
            try:
                # Take numerical inputs from the user
                num1 = float(input("Enter first number: "))
                num2 = float(input("Enter second number: "))
            except ValueError:
                print("Invalid input! Please enter numeric values.")
                continue
            
            # Perform the chosen operation
            if choice == '1':
                print(f"\nResult: {num1} + {num2} = {add(num1, num2)}")
            elif choice == '2':
                print(f"\nResult: {num1} - {num2} = {subtract(num1, num2)}")
            elif choice == '3':
                print(f"\nResult: {num1} * {num2} = {multiply(num1, num2)}")
            elif choice == '4':
                result = divide(num1, num2)
                if isinstance(result, str):
                    print(f"\n{result}")
                else:
                    print(f"\nResult: {num1} / {num2} = {result}")
        else:
            print("Invalid Choice! Please select a valid option from 1 to 5.")

if __name__ == "__main__":
    main()
    