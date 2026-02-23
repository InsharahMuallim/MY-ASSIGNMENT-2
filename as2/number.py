# ------------------------------------------------------------------
# Program: Number System Mathematical Toolkit
# Purpose: A comprehensive collection of mathematical functions 
#          to solve various number system problems via a menu.
# ------------------------------------------------------------------

# 1. Calculates factorial (n!)
def factorial(n):
    if n < 0: return "Not defined for negative numbers"
    res = 1
    for i in range(2, n + 1):
        res *= i
    return res

# 2. Checks if a number is prime
def is_prime(n):
    if n < 2: return False
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            return False
    return True

# 3. Returns the nth Fibonacci number
def fibonacci(n):
    if n <= 0: return 0
    elif n == 1: return 1
    a, b = 0, 1
    for _ in range(2, n + 1):
        a, b = b, a + b
    return b

# 4. Returns sum of the digits
def sum_of_digits(n):
    return sum(int(digit) for digit in str(abs(n)))

# 5. Returns the number reversed
def reverse_number(n):
    # Handles negative numbers by reversing the absolute and re-applying sign
    sign = -1 if n < 0 else 1
    rev = int(str(abs(n))[::-1])
    return rev * sign

# 6. Checks if a number is an Armstrong number
def is_armstrong(n):
    digits = [int(d) for d in str(abs(n))]
    power = len(digits)
    return sum(d**power for d in digits) == abs(n)

# 7. Greatest Common Divisor (Euclidean Algorithm)
def gcd(a, b):
    while b:
        a, b = b, a % b
    return abs(a)

# 8. Least Common Multiple
def lcm(a, b):
    if a == 0 or b == 0: return 0
    return abs(a * b) // gcd(a, b)

# 9. Checks if a number is a Perfect Number
def is_perfect_number(n):
    if n < 1: return False
    divisors = [i for i in range(1, n) if n % i == 0]
    return sum(divisors) == n

# 10. Main Menu Function
def math_menu():
    while True:
        print("\n=== NUMBER SYSTEM MENU ===")
        print("1. Factorial       2. Prime Check     3. Fibonacci")
        print("4. Sum of Digits   5. Reverse Number  6. Armstrong Check")
        print("7. GCD             8. LCM             9. Perfect Number")
        print("10. Exit")
        
        try:
            choice = input("\nSelect an option (1-10): ")
            if choice == '10': break
            
            # Options requiring one input
            if choice in ['1', '2', '3', '4', '5', '6', '9']:
                num = int(input("Enter number: "))
                if choice == '1': print(f"Result: {factorial(num)}")
                elif choice == '2': print(f"Prime: {is_prime(num)}")
                elif choice == '3': print(f"Fibonacci({num}): {fibonacci(num)}")
                elif choice == '4': print(f"Sum of digits: {sum_of_digits(num)}")
                elif choice == '5': print(f"Reversed: {reverse_number(num)}")
                elif choice == '6': print(f"Armstrong: {is_armstrong(num)}")
                elif choice == '9': print(f"Perfect: {is_perfect_number(num)}")
            
            # Options requiring two inputs
            elif choice in ['7', '8']:
                n1 = int(input("Enter first number: "))
                n2 = int(input("Enter second number: "))
                if choice == '7': print(f"GCD: {gcd(n1, n2)}")
                elif choice == '8': print(f"LCM: {lcm(n1, n2)}")
            else:
                print("Invalid Choice.")
        except ValueError:
            print("Please enter valid integers.")

if __name__ == "__main__":
    math_menu()