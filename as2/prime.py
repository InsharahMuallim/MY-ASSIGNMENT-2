# ------------------------------------------------------------------
# Program: Prime Number Checker & Range Finder
# Purpose: This script checks if a specific number is prime and 
#          finds all prime numbers within a user-defined range.
# ------------------------------------------------------------------

def is_prime(n):
    """Function to check if a number is prime."""
    # Rule: Prime numbers are greater than 1
    if n <= 1:
        return False
    # Rule: 2 is the only even prime number
    if n == 2:
        return True
    # If divisible by any number from 2 up to the square root of n, it's not prime
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            return False
    return True

def prime_tool():
    print("--- Prime Number Tool ---")
    
    try:
        # Part 1: Single Number Check
        num = int(input("Enter a number to check: "))
        
        if is_prime(num):
            print(f"{num} is a PRIME number")
        else:
            # Adding helpful context for non-primes
            if num <= 1:
                print(f"{num} is NOT a prime number (primes must be > 1)")
            else:
                print(f"{num} is NOT a prime number")

        # Part 2: Range Finder
        print("\n--- Find Primes in a Range ---")
        start = int(input("Enter start range: "))
        end = int(input("Enter end range: "))
        
        primes_in_range = []
        for i in range(start, end + 1):
            if is_prime(i):
                primes_in_range.append(str(i))
        
        # Display results joined by commas
        if primes_in_range:
            print(f"Prime numbers: {', '.join(primes_in_range)}")
        else:
            print("No prime numbers found in this range.")

    except ValueError:
        print("Error: Please enter valid whole numbers.")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")

# Run the program
if __name__ == "__main__":
    prime_tool()