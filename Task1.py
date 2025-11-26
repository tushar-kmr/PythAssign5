
# Dictonary of students and their marks
students = {"Alice": 85, "Ayush": 92, "Bob": 78, "Charlie": 90, "Ram": 50}

# Ask user to input a student's name and display their marks
stu = input("Enter the student's name: ")
if stu in students:
    print(f"{stu}'s marks: {students[stu]}")
else:
    print(f"No record found for student: {stu}")
