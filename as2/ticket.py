# ------------------------------------------------------------------
# Program: Movie Ticket Pricing System
# Purpose: Calculates ticket prices based on age categories and 
#          applies weekend discounts based on the day of the week.
# ------------------------------------------------------------------

def calculate_ticket_price():
    print("--- Cinema Ticket Booking System ---")
    
    try:
        # Taking inputs from the user
        age = int(input("Enter your age: "))
        day = input("Enter day of the week (e.g., Monday, Sunday): ").strip().capitalize()
        num_tickets = int(input("How many tickets do you want to buy? "))
        
        # 1. Determine Base Price based on Age
        if age < 3:
            category = "Infant"
            base_price = 0
        elif 3 <= age <= 12:
            category = "Child"
            base_price = 150
        elif 13 <= age <= 59:
            category = "Adult"
            base_price = 300
        else:
            category = "Senior"
            base_price = 200
            
        # 2. Determine Discount based on the Day
        # Weekend days get 20% off
        weekend_days = ["Friday", "Saturday", "Sunday"]
        discount_rate = 0.20 if day in weekend_days else 0.0
        
        # 3. Calculations
        total_base = base_price * num_tickets
        total_discount = total_base * discount_rate
        final_total = total_base - total_discount
        
        # --- Display Receipt ---
        print("\n" + "="*35)
        print("         BOOKING SUMMARY")
        print("="*35)
        print(f"Category      : {category}")
        print(f"Day           : {day}")
        print(f"Tickets       : {num_tickets}")
        print(f"Base Price    : ₹{base_price:.2f} per ticket")
        print("-" * 35)
        
        print(f"Subtotal      : ₹{total_base:.2f}")
        
        if discount_rate > 0:
            print(f"Discount (20%): -₹{total_discount:.2f}")
        else:
            print("Discount      : ₹0.00 (Mon-Thu rates)")
            
        print("-" * 35)
        print(f"TOTAL AMOUNT  : ₹{final_total:.2f}")
        print("="*35)
        print("    Enjoy your movie!")

    except ValueError:
        print("Error: Please enter a valid number for age and ticket quantity.")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")

if __name__ == "__main__":
    calculate_ticket_price()