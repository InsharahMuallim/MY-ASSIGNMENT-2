# ------------------------------------------------------------------
# Program: Subject Grade & Result Calculator
# Purpose: This script calculates the total marks, percentage, 
#          grade, and pass/fail status for 5 subjects.
# ------------------------------------------------------------------

def calculate_grades():
    print("--- Student Grade Calculator ---")
    
    try:
        # We can use a list to store the subjects and their marks
        # This makes it easier to display them later
        subjects = ["Math", "Science", "English", "History", "Computer"]
        marks = []
        
        # Taking inputs for each subject
        for sub in subjects:
            score = float(input(f"Enter marks for {sub} (out of 100): "))
            
            # Validation for marks range
            if score < 0 or score > 100:
                print("Invalid input! Marks must be between 0 and 100.")
                return
            marks.append(score)

        # 1. & 2. Calculate Total
        total_marks = sum(marks)
        percentage = (total_marks / 500) * 100

        # 3. Determine Grade based on Percentage
        # Logic follows the specific scale provided in the assignment
        if percentage >= 90:
            grade = "A+ (Outstanding)"
        elif percentage >= 80:
            grade = "A (Excellent)"
        elif percentage >= 70:
            grade = "B (Good)"
        elif percentage >= 60:
            grade = "C (Average)"
        elif percentage >= 50:
            grade = "D (Pass)"
        else:
            grade = "F (Fail)"

        # 4. Result: Pass/Fail
        # Requirement: Pass only if ALL subjects are >= 40
        is_pass = True
        for m in marks:
            if m < 40:
                is_pass = False
                break
        
        result = "PASS" if is_pass else "FAIL"

        # --- Display Results ---
        print("\n" + "="*30)
        print("        MARK SHEET")
        print("="*30)
        for i in range(len(subjects)):
            print(f"{subjects[i].ljust(10)} : {marks[i]}")
        
        print("-" * 30)
        print(f"Total Marks: {total_marks}/500")
        print(f"Percentage : {percentage}%")
        print(f"Grade      : {grade}")
        print(f"Final Result: {result}")
        print("="*30)

    except ValueError:
        print("Error: Please enter numeric values for marks.")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")

if __name__ == "__main__":
    calculate_grades()