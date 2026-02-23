# ------------------------------------------------------------------
# Program: Advanced Text Analysis System
# Purpose: A modular toolkit that uses multiple specialized functions 
#          to perform a deep-dive analysis of any given string.
# ------------------------------------------------------------------

# 1. Counts total words by splitting the string
def count_words(text):
    return len(text.split())

# 2. Counts total vowels (a, e, i, o, u)
def count_vowels(text):
    vowels = "aeiouAEIOU"
    return sum(1 for char in text if char in vowels)

# 3. Counts consonants (letters that aren't vowels)
def count_consonants(text):
    vowels = "aeiouAEIOU"
    return sum(1 for char in text if char.isalpha() and char not in vowels)

# 4. Reverses the entire string
def reverse_text(text):
    return text[::-1]

# 5. Checks if text is a palindrome (ignoring case and spaces)
def is_palindrome(text):
    clean_text = text.lower().replace(" ", "")
    return clean_text == clean_text[::-1]

# 6. Returns a version of the text with all vowels removed
def remove_vowels(text):
    vowels = "aeiouAEIOU"
    return "".join([char for char in text if char not in vowels])

# 7. Returns a dictionary showing how many times each word appears
def word_frequency(text):
    words = text.lower().split()
    frequency = {}
    for word in words:
        frequency[word] = frequency.get(word, 0) + 1
    return frequency

# 8. Finds the first longest word in the string
def longest_word(text):
    words = text.split()
    if not words:
        return "", 0
    longest = max(words, key=len)
    return longest, len(longest)

# 9. Main Controller: Calls all functions and prints the report
def analyze_text(text):
    if not text.strip():
        print("Please enter some text to analyze.")
        return

    print("\n=== TEXT ANALYSIS ===")
    print(f"Words:           {count_words(text)}")
    print(f"Vowels:          {count_vowels(text)}")
    print(f"Consonants:      {count_consonants(text)}")
    print(f"Reversed:        {reverse_text(text)}")
    print(f"Palindrome:      {'Yes' if is_palindrome(text) else 'No'}")
    print(f"Without vowels:  {remove_vowels(text)}")
    
    word, length = longest_word(text)
    print(f"Longest word:    {word} ({length} letters)")
    
    freq = word_frequency(text)
    # Formatting dictionary for clean output
    freq_str = ", ".join([f"{k}: {v}" for k, v in freq.items()])
    print(f"Word Frequency:  {freq_str}")

# Entry point
if __name__ == "__main__":
    user_text = input("Enter text: ")
    analyze_text(user_text)