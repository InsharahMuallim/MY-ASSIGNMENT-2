# ------------------------------------------------------------------
# Program: Sum and Average Calculator
# Purpose: This script collects a user-defined amount of numbers
#          and calculates basic statistics (Sum, Avg, Max, Min).
# ------------------------------------------------------------------

def calculate_stats():
    print("--- Number Statistics Calculator ---")
    
    try:
        # Step 1: Ask how many numbers the user wants to process
        count = int(input("How many numbers? "))
        
        if count <= 0:
            print("Please enter a number greater than 0.")
            return

        # List to store the numbers
        numbers = []

        # Step 2: Loop to take 'n' inputs
        for i in range(1, count + 1):
            val = float(input(f"Enter number {i}: "))
            numbers.append(val)

        # Step 3: Perform calculations
        # I'm using Python's built-in functions as it's the most efficient way
        total_sum = sum(numbers)
        average = total_sum / count
        max_num = max(numbers)
        min_num = min(numbers)

        # --- Displaying the Results ---
        print("\nResults:")
        print(f"Sum:      {total_sum}")
        print(f"Average:  {average}")
        print(f"Maximum:  {max_num}")
        print(f"Minimum:  {min_num}")

    except ValueError:
        print("Error: Please enter valid numbers.")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")

# Run the program
if __name__ == "__main__":
    calculate_stats()