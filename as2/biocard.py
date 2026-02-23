# ------------------------------------------------------------------
# Program: Student Bio Card Generator
# Purpose: This script displays a student's personal info inside a 
#          nicely formatted ASCII box using basic string manipulation.
# ------------------------------------------------------------------

def display_bio_card():
    # Setting up the variables for the student info
    # I'm using descriptive names as per the assignment requirements
    student_name = "Insha"
    student_age = 21
    student_course = "Python Programming"
    student_college = "Aitm University"
    student_email = "insha@gmail.com"
    
    try:
        # I'm using f-strings for formatting to keep the code clean.
        # The card width is roughly 32 characters based on the sample.
        
        print("╔════════════════════════════════╗")
        print("║       STUDENT BIO CARD         ║")
        print("╠════════════════════════════════╣")
        
        # Using ljust(22) to make sure the text aligns properly 
        # within the 32-character wide box.
        print(f"║ Name    : {student_name.ljust(21)}║")
        print(f"║ Age     : {str(student_age).ljust(2) + ' years'.ljust(19)}║")
        print("║                                ║")
        print(f"║ Course  : {student_course.ljust(21)}║")
        print(f"║ College : {student_college.ljust(21)}║")
        print(f"║ Email   : {student_email.ljust(21)}║")
        print("╚════════════════════════════════╝")
        
    except Exception as e:
        # Basic error handling in case there's an issue with data types or display
        print(f"Oops! Something went wrong while printing the card: {e}")

# Running the function
if __name__ == "__main__":
    display_bio_card()