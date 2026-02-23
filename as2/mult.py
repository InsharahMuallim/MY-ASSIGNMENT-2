# ------------------------------------------------------------------
# Program: Multiplication Table Generator
# Purpose: Generates a specific table based on user input and 
#          includes a bonus 10x10 multiplication grid.
# ------------------------------------------------------------------

def multiplication_tool():
    print("--- Multiplication Table Generator ---")
    
    try:
        # Part 1: Specific Table
        num = int(input("Enter number: "))
        table_range = int(input("Enter range (end): "))
        
        print(f"\nMultiplication Table of {num}")
        print("-" * 25)
        
        # Simple loop to print the table line by line
        for i in range(1, table_range + 1):
            result = num * i
            print(f"{num} x {i} = {result}")
        
        # ----------------------------------------------------------
        # BONUS: Full 1-10 Multiplication Grid
        # ----------------------------------------------------------
        print("\n" + "="*50)
        print("BONUS: 1-10 MULTIPLICATION GRID")
        print("="*50)
        
        # Print the header row
        print("    ", end="")
        for i in range(1, 11):
            print(f"{i:4}", end="")
        print("\n" + "    " + "-" * 40)
        
        # Nested loop to create the grid
        for row in range(1, 11):
            # Print the side index (1, 2, 3...)
            print(f"{row:2} |", end="")
            for col in range(1, 11):
                # Calculate and print the cell value
                # :4 ensures numbers align in 4-character spaces
                print(f"{row * col:4}", end="")
            print() # Move to the next line

    except ValueError:
        print("Error: Please enter whole numbers only.")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")

if __name__ == "__main__":
    multiplication_tool()