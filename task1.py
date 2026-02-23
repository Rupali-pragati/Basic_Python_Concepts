#  Create dictionary of student marks
marks = {
    "Rupali": 85,
    "Pragati": 90,
    "Amit": 78,
    "Sneha": 92,
    "Rahul": 88
}
# Ask user for student name
name = input("Enter the student's name: ")
# Retrieve and display marks
if name in marks:
    print(f"{name}'s marks: {marks[name]}")
else:
    print("Student not found in the records.")