# ------------------------------------------------------------------
# Program: Modular Function-Based Calculator
# Purpose: A menu-driven calculator that uses separate functions 
#          for each math operation to demonstrate code modularity.
# ------------------------------------------------------------------

# 1. Function for Addition
def add(a, b):
    return a + b

# 2. Function for Subtraction
def subtract(a, b):
    return a - b

# 3. Function for Multiplication
def multiply(a, b):
    return a * b

# 4. Function for Division with error handling
def divide(a, b):
    if b == 0:
        return "Error: Division by zero is not allowed."
    return a / b

# 5. Function for Modulus
def modulus(a, b):
    if b == 0:
        return "Error: Cannot perform modulus by zero."
    return a % b

# 6. Function for Power (Exponentiation)
def power(a, b):
    return a ** b

# 7. Main Function: The Menu System
def calculator():
    print("=== Function-Based Calculator ===")
    
    while True:
        print("\n--- SELECT AN OPERATION ---")
        print("1. Addition (+)")
        print("2. Subtraction (-)")
        print("3. Multiplication (*)")
        print("4. Division (/)")
        print("5. Modulus (%)")
        print("6. Power (^)")
        print("7. Exit")
        
        try:
            choice = input("\nEnter choice (1-7): ")
            
            if choice == '7':
                print("Exiting calculator. Goodbye!")
                break
                
            if choice in ['1', '2', '3', '4', '5', '6']:
                num1 = float(input("Enter first number: "))
                num2 = float(input("Enter second number: "))
                
                # Logic to call the appropriate function based on user choice
                if choice == '1':
                    print(f"Result: {num1} + {num2} = {add(num1, num2)}")
                elif choice == '2':
                    print(f"Result: {num1} - {num2} = {subtract(num1, num2)}")
                elif choice == '3':
                    print(f"Result: {num1} * {num2} = {multiply(num1, num2)}")
                elif choice == '4':
                    print(f"Result: {divide(num1, num2)}")
                elif choice == '5':
                    print(f"Result: {modulus(num1, num2)}")
                elif choice == '6':
                    print(f"Result: {num1} ^ {num2} = {power(num1, num2)}")
            else:
                print("Invalid choice! Please select a number between 1 and 7.")
                
        except ValueError:
            print("Error: Please enter numeric values only.")
        except Exception as e:
            print(f"An unexpected error occurred: {e}")

# Entry point for the program
if __name__ == "__main__":
    calculator()