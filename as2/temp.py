# ------------------------------------------------------------------
# Program: Universal Temperature Converter
# Purpose: A menu-driven tool to convert temperatures between 
#          Celsius, Fahrenheit, and Kelvin using standard formulas.
# ------------------------------------------------------------------

def temperature_menu():
    while True:
        # Displaying the Menu to the user
        print("\n--- Temperature Converter Menu ---")
        print("1. Celsius to Fahrenheit")
        print("2. Fahrenheit to Celsius")
        print("3. Celsius to Kelvin")
        print("4. Kelvin to Celsius")
        print("5. Fahrenheit to Kelvin")
        print("6. Kelvin to Fahrenheit")
        print("7. Exit")
        
        try:
            choice = input("\nEnter your choice (1-7): ")
            
            # Handling the Exit condition first
            if choice == '7':
                print("Exiting... Thank you for using the converter!")
                break
            
            # Only ask for temperature if the choice is valid (1-6)
            if choice in ['1', '2', '3', '4', '5', '6']:
                temp = float(input("Enter the temperature value: "))
            else:
                print("Invalid choice! Please select a number between 1 and 7.")
                continue

            # Conversion Logic based on formulas provided
            if choice == '1':
                # Celsius to Fahrenheit
                result = (temp * 9/5) + 32
                print(f"{temp}°C is equal to {round(result, 2)}°F")
                
            elif choice == '2':
                # Fahrenheit to Celsius
                result = (temp - 32) * 5/9
                print(f"{temp}°F is equal to {round(result, 2)}°C")
                
            elif choice == '3':
                # Celsius to Kelvin
                result = temp + 273.15
                print(f"{temp}°C is equal to {round(result, 2)}K")
                
            elif choice == '4':
                # Kelvin to Celsius
                result = temp - 273.15
                print(f"{temp}K is equal to {round(result, 2)}°C")
                
            elif choice == '5':
                # Fahrenheit to Kelvin
                result = (temp - 32) * 5/9 + 273.15
                print(f"{temp}°F is equal to {round(result, 2)}K")
                
            elif choice == '6':
                # Kelvin to Fahrenheit
                result = (temp - 273.15) * 9/5 + 32
                print(f"{temp}K is equal to {round(result, 2)}°F")

        except ValueError:
            # Handles cases where the user enters text instead of a number
            print("Error: Please enter a valid numeric temperature.")
        except Exception as e:
            print(f"An unexpected error occurred: {e}")

# Main entry point
if __name__ == "__main__":
    temperature_menu()