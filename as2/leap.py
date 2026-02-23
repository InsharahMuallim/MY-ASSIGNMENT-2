# ------------------------------------------------------------------
# Program: Leap Year Logic Checker
# Purpose: This script determines if a year is a leap year based on
#          standard calendar rules and explains the reasoning.
# ------------------------------------------------------------------

def check_leap_year():
    print("--- Leap Year Checker ---")
    
    try:
        # Taking year input from the user
        year = int(input("Enter a year to check: "))
        
        # Rule implementation:
        # 1. Divisible by 4
        # 2. AND (NOT divisible by 100 OR divisible by 400)
        
        is_leap = False
        reason = ""
        
        if year % 4 == 0:
            if year % 100 == 0:
                if year % 400 == 0:
                    is_leap = True
                    reason = "It is divisible by 4, 100, and 400."
                else:
                    is_leap = False
                    reason = "It is divisible by 4 and 100, but not by 400."
            else:
                is_leap = True
                reason = "It is divisible by 4 but not by 100."
        else:
            is_leap = False
            reason = "It is not divisible by 4."

        # Displaying the final result
        print("\n--- Result ---")
        if is_leap:
            print(f"Year: {year}")
            print(f"Status: LEAP YEAR")
            print(f"Reason: {reason}")
        else:
            print(f"Year: {year}")
            print(f"Status: NOT A LEAP YEAR")
            print(f"Reason: {reason}")

    except ValueError:
        print("Error: Please enter a valid integer for the year.")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")

# Entry point
if __name__ == "__main__":
    check_leap_year()