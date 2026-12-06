# Line 1: Create a blueprint (Class) named StudentResult for our School & College Portal.
class StudentResult:

    # Line 2: The __init__ function runs automatically when we register a new student.
    def __init__(self, student_name, exam_marks):
        # Line 3: PUBLIC variable — teachers and students can openly see the student's name.
        self.student_name = student_name
        # Line 4: PRIVATE variable (starts with __) — locked inside the portal so nobody can tamper with marks!
        self.__marks = 0
        # Line 5: Call our safe Setter method right away so the initial marks are also checked for rules.
        self.set_marks(exam_marks)

    # Line 6: GETTER method — a safe read-only window to VIEW the student's private marks.
    def get_marks(self):
        # Line 7: Return the hidden marks without letting outside code modify them directly.
        return self.__marks

    # Line 8: SETTER method — a security gatekeeper that checks rules BEFORE saving new marks.
    def set_marks(self, new_marks):
        # Line 9: Real-world rule check — valid exam marks must be between 0 and 100 only!
        if 0 <= new_marks <= 100:
            # Line 10: Since we are INSIDE the class, we can safely update self.__marks.
            self.__marks = new_marks
            print(f"Portal Saved: {self.student_name}'s marks updated to {self.__marks}.")
        else:
            # Line 11: Reject impossible numbers like 145 or -20 to keep the database clean!
            print(f"Portal Error: {new_marks} is invalid! Marks must be between 0 and 100.")

    # Line 12: Helper method — safely uses the private marks inside the class to calculate the grade.
    def get_grade(self):
        # Line 13: Check if marks are 90 or above for the top grade.
        if self.__marks >= 90:
            return "A+ (Distinction)"
        # Line 14: Otherwise, check if marks are 60 or above for a passing grade.
        elif self.__marks >= 60:
            return "B (Pass)"
        # Line 15: If marks are below 60, return a supportive message.
        else:
            return "Needs Improvement"




# --- USING THE REAL-WORLD STUDENT PORTAL (Outside the Class) ---

# Line 16: Register a new student named Ananya with 85 marks.
student1 = StudentResult("Ananya", 85)

# Line 17: Read her marks and grade safely using our Getter methods.
print("Current Marks:", student1.get_marks())
print("Result Grade:", student1.get_grade())

# Line 18: Try to enter an invalid score of 145 — our Setter rule blocks this mistake!
student1.set_marks(145)

# Line 19: Update her score with a valid number (94) — our Setter accepts and saves it!
student1.set_marks(94)

# Line 20: Print the updated grade after the safe change.
print("Updated Grade:", student1.get_grade())
