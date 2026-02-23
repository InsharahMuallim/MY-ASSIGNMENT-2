# ------------------------------------------------------------------
# Program: Restaurant Bill Splitter
# Purpose: Calculates tax, tip, and total amounts for a group bill.
#          Uses basic math logic to split the final cost evenly.
# ------------------------------------------------------------------

def calculate_bill():
    print("--- Restaurant Bill Splitter ---")
    
    try:
        # Getting user inputs for the bill details
        subtotal = float(input("Enter total bill: "))
        num_people = int(input("Number of people: "))
        tax_percent = float(input("Tax percentage: "))
        tip_percent = float(input("Tip percentage: "))
        
        # Calculation Logic:
        # 1. Calculate Tax amount based on the subtotal
        tax_amount = (tax_percent / 100) * subtotal
        
        # 2. Calculate the bill after tax is added
        after_tax = subtotal + tax_amount
        
        # 3. Calculate Tip (standard logic tips on the subtotal)
        tip_amount = (tip_percent / 100) * subtotal
        
        # 4. Final grand total
        total_bill = after_tax + tip_amount
        
        # 5. Split the total among the group
        per_person = total_bill / num_people
        
        # Displaying the results in a formatted breakdown
        # Using :.2f ensures the currency always shows two decimal places
        print("\n=== BILL BREAKDOWN ===")
        print(f"Subtotal:    ₹{subtotal:>8.2f}")
        print(f"Tax ({tax_percent}%):   ₹{tax_amount:>8.2f}")
        print(f"After tax:   ₹{after_tax:>8.2f}")
        print(f"Tip ({tip_percent}%):   ₹{tip_amount:>8.2f}")
        print("-" * 25)
        print(f"Total:       ₹{total_bill:>8.2f}")
        print(f"Per person:  ₹{per_person:>8.2f}")
        print("-" * 25)

    except ZeroDivisionError:
        print("Error: The number of people must be at least 1.")
    except ValueError:
        print("Error: Please enter valid numbers for the bill, percentages, and people.")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")

# Entry point for the program
if __name__ == "__main__":
    calculate_bill()