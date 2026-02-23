# ------------------------------------------------------------------
# Program: Factorial Calculator with Steps
# Purpose: This script calculates the factorial of a number using a
#          loop and displays the step-by-step multiplication.
# ------------------------------------------------------------------

def calculate_factorial():
    print("--- Factorial Step-by-Step ---")
    
    try:
        # Taking input from the user
        num = int(input("Enter a number: "))
        
        # Rule 1: Factorials of negative numbers are not defined
        if num < 0:
            print("Factorial is not defined for negative numbers.")
            return
            
        # Rule 2: Factorial of 0 is 1
        if num == 0:
            print("0! = 1")
            return

        # Using a loop to calculate factorial and store the steps
        factorial_result = 1
        steps = []
        
        # We count down from num to 1
        for i in range(num, 0, -1):
            factorial_result *= i
            steps.append(str(i))
        
        # Joining the steps list with the ' × ' symbol for the display
        calculation_path = " × ".join(steps)
        
        # Final Output Display
        print(f"\n{num}! = {calculation_path} = {factorial_result:,}")

    except ValueError:
        print("Error: Please enter a valid whole number.")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")

# Run the program
if __name__ == "__main__":
    calculate_factorial()