# ------------------------------------------------------------------
# Program: Number Guessing Game (Best Score Edition)
# Purpose: A classic random number game that tracks user performance
#          and provides helpful "hot/cold" hints.
# ------------------------------------------------------------------

import random

def play_game(best_score):
    # Rule: Computer picks a random number between 1 and 100
    secret_number = random.randint(1, 100)
    attempts_allowed = 7
    attempts_used = 0
    
    print("\n" + "="*40)
    print("I'm thinking of a number between 1 and 100.")
    print(f"You have {attempts_allowed} attempts. Good luck!")
    if best_score < 100:
        print(f"Current Best Score: {best_score} attempts")
    print("="*40)

    while attempts_used < attempts_allowed:
        try:
            guess = int(input(f"\nAttempt {attempts_used + 1} - Enter your guess: "))
            attempts_used += 1

            # Rule 2: If correct
            if guess == secret_number:
                print(f"CONGRATULATIONS! You found it in {attempts_used} attempts!")
                return attempts_used
            
            # Bonus: "Close" Hint (within 5 numbers)
            diff = abs(guess - secret_number)
            if diff <= 5:
                print("Hint: You are VERY close!")

            # Rule 1: High/Low feedback
            if guess < secret_number:
                print("Too Low! Try a higher number.")
            else:
                print("Too High! Try a lower number.")

            print(f"Attempts remaining: {attempts_allowed - attempts_used}")

        except ValueError:
            print("Invalid input! Please enter a whole number.")
            # We don't count an invalid input as an attempt
            continue

    # Rule 3: If failed
    print("\nGAME OVER!")
    print(f"The number was: {secret_number}")
    return None

def main_system():
    # We initialize best_score with a high number
    best_score = 100 
    
    while True:
        result = play_game(best_score)
        
        # Track best score bonus
        if result and result < best_score:
            best_score = result
            print(f"NEW BEST SCORE: {best_score}!")

        # Rule 4: Ask to play again
        choice = input("\nWould you like to play again? (yes/no): ").lower().strip()
        if choice != 'yes':
            print("\nThanks for playing! See you next time.")
            break

if __name__ == "__main__":
    main_system()