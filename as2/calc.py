# ------------------------------------------------------------------
# Program: Simple Math Calculator
# Purpose: This script takes two numbers from the user and performs 
#          all basic arithmetic operations.
# ------------------------------------------------------------------

def start_calculator():
    print("--- Simple Python Calculator ---")
    
    try:
        # Taking inputs from the user
        # I used float() instead of int() so the user can enter decimals too
        num1 = float(input("Enter first number: "))
        num2 = float(input("Enter second number: "))
        
        print("\nResults:")
        
        # 1. Addition
        print(f"{num1} + {num2} = {num1 + num2}")
        
        # 2. Subtraction
        print(f"{num1} - {num2} = {num1 - num2}")
        
        # 3. Multiplication
        print(f"{num1} * {num2} = {num1 * num2}")
        
        # 4. Division (with handling for division by zero)
        if num2 != 0:
            # Rounding to 2 decimal places to match the sample output format
            print(f"{num1} / {num2} = {round(num1 / num2, 2)}")
            # 5. Modulus
            print(f"{num1} % {num2} = {num1 % num2}")
        else:
            print("Division & Modulus: Error (cannot divide by zero)")
            
        # 6. Exponentiation (num1 raised to the power of num2)
        print(f"{num1} ^ {num2} = {num1 ** num2}")

    except ValueError:
        # This catches cases where the user types letters instead of numbers
        print("Invalid input! Please enter numeric values only.")
    except Exception as error:
        # Catch-all for any other unexpected issues
        print(f"An error occurred: {error}")

# Run the program
if __name__ == "__main__":
    start_calculator()