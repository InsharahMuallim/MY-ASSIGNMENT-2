# ------------------------------------------------------------------
# Program: Number Pattern Printer
# Purpose: This script generates different mathematical number patterns
#          based on user choice and a specified height.
# ------------------------------------------------------------------

def print_patterns():
    print("--- Number Pattern Printer ---")
    
    try:
        # Step 1: User chooses the pattern type
        print("\nAvailable Patterns:")
        print("1. Increasing numbers (1, 1 2, ...)")
        print("2. Same numbers in row (1, 2 2, ...)")
        print("3. Decreasing inverted triangle")
        print("4. Number Pyramid (1, 121, 12321, ...)")
        
        choice = int(input("\nChoose pattern (1-4): "))
        height = int(input("Enter height of the pattern: "))

        print("\nResulting Pattern:\n")

        # Pattern 1: Increasing row numbers
        if choice == 1:
            for i in range(1, height + 1):
                for j in range(1, i + 1):
                    print(j, end=" ")
                print() # Moves to the next line

        # Pattern 2: Repeating numbers per row
        elif choice == 2:
            for i in range(1, height + 1):
                for j in range(1, i + 1):
                    print(i, end=" ")
                print()

        # Pattern 3: Inverted decreasing triangle
        elif choice == 3:
            for i in range(height, 0, -1):
                for j in range(i, 0, -1):
                    print(j, end=" ")
                print()

        # Pattern 4: Number Pyramid (Palindromic)
        elif choice == 4:
            for i in range(1, height + 1):
                # Part A: Increasing side
                for j in range(1, i + 1):
                    print(j, end="")
                # Part B: Decreasing side
                for j in range(i - 1, 0, -1):
                    print(j, end="")
                print()

        else:
            print("Invalid choice! Please select between 1 and 4.")

    except ValueError:
        print("Error: Please enter valid whole numbers for choice and height.")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")

# Main entry point
if __name__ == "__main__":
    print_patterns()