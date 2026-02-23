# ------------------------------------------------------------------
# Program: Simple ATM Simulator
# Purpose: Simulates basic banking functions like deposits and 
#          withdrawals with a minimum balance requirement.
# ------------------------------------------------------------------

def start_atm():
    # Initial balance set as per assignment requirements
    current_balance = 10000.0
    MIN_BALANCE = 500.0
    
    print("=== WELCOME TO CAMPUSPE BANK ATM ===")
    
    while True:
        # Displaying the Menu
        print("\nATM SIMULATOR")
        print("1. Check Balance")
        print("2. Deposit")
        print("3. Withdraw")
        print("4. Exit")
        
        try:
            choice = input("Enter choice: ")
            
            if choice == '1':
                # Just displaying the current balance
                print(f"Your current balance is: ₹{current_balance:.2f}")
                
            elif choice == '2':
                amount = float(input("Enter amount to deposit: "))
                if amount > 0:
                    current_balance += amount
                    print(f"Deposit successful! \nNew balance: ₹{current_balance:.2f}")
                else:
                    print("Invalid amount. Deposit must be greater than zero.")
                    
            elif choice == '3':
                amount = float(input("Enter amount to withdraw: "))
                
                # Rule 1: Check if withdrawal is possible
                if amount <= 0:
                    print("Please enter a valid amount to withdraw.")
                # Rule 2: Ensure enough money exists AND it doesn't drop below ₹500
                elif current_balance - amount < MIN_BALANCE:
                    print("Transaction failed!")
                    print(f"Reason: You must maintain a minimum balance of ₹{MIN_BALANCE}.")
                else:
                    current_balance -= amount
                    print(f"Withdrawal successful! \nNew balance: ₹{current_balance:.2f}")
                    
            elif choice == '4':
                print("Thank you for using our ATM. Have a great day!")
                break
                
            else:
                print("Invalid choice! Please select 1, 2, 3, or 4.")
                
        except ValueError:
            print("Error: Please enter a valid numerical value.")
        except Exception as e:
            print(f"An unexpected error occurred: {e}")

# Run the Simulator
if __name__ == "__main__":
    start_atm()