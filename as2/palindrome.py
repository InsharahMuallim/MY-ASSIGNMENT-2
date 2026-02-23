# ------------------------------------------------------------------
# Program: Palindrome Checker
# Purpose: This script verifies if a word or number is a palindrome.
#          It handles case-insensitivity and provides a visual 
#          step-by-step verification.
# ------------------------------------------------------------------

def check_palindrome():
    print("--- Universal Palindrome Checker ---")
    
    try:
        # Taking input as a string to handle both words and numbers
        user_input = input("Enter word/number: ").strip()
        
        if not user_input:
            print("Error: Input cannot be empty.")
            return

        # Step 1: Prepare the string for comparison
        # We convert to lowercase so 'Racecar' matches 'racecar'
        clean_input = user_input.lower()
        
        # Step 2: Reverse the string using slicing
        reversed_input = clean_input[::-1]
        
        # We also create a version for display that keeps the original casing 
        # but reversed, to match the sample output exactly.
        display_reversed = user_input[::-1]

        # Step 3: Verification display
        print(f"Original: {user_input}")
        print(f"Reversed: {display_reversed}")
        
        print("\n--- Verification ---")
        # Logic: Compare the lowercase versions
        if clean_input == reversed_input:
            print(f"Step 1: '{clean_input}' == '{reversed_input}'")
            print("Result: PALINDROME ")
        else:
            print(f"Step 1: '{clean_input}' != '{reversed_input}'")
            print("Result: NOT A PALINDROME ")

    except Exception as e:
        print(f"An unexpected error occurred: {e}")

# Run the program
if __name__ == "__main__":
    check_palindrome()