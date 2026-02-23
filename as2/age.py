# ------------------------------------------------------------------
# Program: Age Calculator
# Purpose: This script calculates various age metrics (months, days, 
#          hours, etc.) based on a user's birth year.
#          Includes a bonus section for exact birth date calculations.
# ------------------------------------------------------------------

import datetime

def calculate_age():
    print("--- Age Metrics Calculator ---")
    
    try:
        # Step 1: Basic calculation based on year
        birth_year = int(input("Enter your birth year (e.g., 1995): "))
        current_year = datetime.date.today().year
        
        # Calculating age metrics
        age_years = current_year - birth_year
        age_months = age_years * 12
        age_days = age_years * 365  # As per requirement: approx 365 days/year
        age_hours = age_days * 24
        age_minutes = age_hours * 60
        years_to_100 = 100 - age_years
        
        print(f"\nResults based on Birth Year ({birth_year}):")
        print(f"1. Current Age      : {age_years} years")
        print(f"2. Age in Months    : {age_months:,} months")
        print(f"3. Age in Days      : {age_days:,} days (approx)")
        print(f"4. Age in Hours     : {age_hours:,} hours")
        print(f"5. Age in Minutes   : {age_minutes:,} minutes")
        print(f"6. Years until 100  : {years_to_100} years")
        
        # ----------------------------------------------------------
        # BONUS: Precise Calculation using exact date
        # ----------------------------------------------------------
        print("\n--- Bonus: Precise Calculation ---")
        want_bonus = input("Would you like a precise calculation? (yes/no): ").lower()
        
        if want_bonus == 'yes':
            day = int(input("Enter birth day (1-31): "))
            month = int(input("Enter birth month (1-12): "))
            
            # Creating date objects for precise math
            birth_date = datetime.date(birth_year, month, day)
            today = datetime.date.today()
            
            # Timedelta object gives the exact difference in days
            precise_diff = today - birth_date
            precise_days = precise_diff.days
            
            if precise_days < 0:
                print("Error: Birth date cannot be in the future!")
            else:
                # Calculating more accurate years
                precise_years = precise_days // 365
                print(f"Precise Age in Days: {precise_days:,} days")
                print(f"Precise Age in Years: {precise_years} years")
                
    except ValueError:
        print("Invalid input! Please enter whole numbers for years, months, and days.")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")

if __name__ == "__main__":
    calculate_age()