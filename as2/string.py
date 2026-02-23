# ------------------------------------------------------------------
# Program: String Manipulator
# Purpose: This script performs various text analysis and 
#          transformation operations on a user-provided sentence.
# ------------------------------------------------------------------

def process_sentence():
    # Prompt the user for input
    user_input = input("Enter a sentence: ")
    
    try:
        # 1. Original sentence
        print(f"Original: {user_input}")
        
        # 2. Total characters (with spaces)
        # len() counts everything in the string
        char_with_spaces = len(user_input)
        print(f"Characters (with spaces): {char_with_spaces}")
        
        # 3. Total characters (without spaces)
        # We replace spaces with an empty string and then count
        char_no_spaces = len(user_input.replace(" ", ""))
        print(f"Characters (without spaces): {char_no_spaces}")
        
        # 4. Total words
        # split() creates a list of words based on spaces
        words_list = user_input.split()
        word_count = len(words_list)
        print(f"Words: {word_count}")
        
        # 5, 6, 7. Case transformations
        print(f"UPPERCASE: {user_input.upper()}")
        print(f"lowercase: {user_input.lower()}")
        print(f"Title Case: {user_input.title()}")
        
        # 8 & 9. First and Last word
        # We check if words_list is not empty to avoid errors
        if word_count > 0:
            print(f"First word: {words_list[0]}")
            print(f"Last word: {words_list[-1]}")
        else:
            print("First word: N/A")
            print("Last word: N/A")
            
        # 10. Reversed sentence
        # String slicing [::-1] reverses the entire character sequence
        reversed_text = user_input[::-1]
        print(f"Reversed: {reversed_text}")

    except Exception as e:
        print(f"An error occurred during processing: {e}")

# Run the manipulator
if __name__ == "__main__":
    process_sentence()