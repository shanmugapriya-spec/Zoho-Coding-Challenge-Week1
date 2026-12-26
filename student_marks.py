
# Student Marks and Grade Calculator

# Variables
student_name = input("Enter student name: ")
total_subjects = 3
total_marks = 0

# Input and For Loop
for i in range(1, total_subjects + 1):
    marks = int(input("Enter marks for subject " + str(i) + ": "))
    total_marks += marks

# Calculate Average
average = total_marks / total_subjects

# Output
print("\nStudent Name:", student_name)
print("Total Marks:", total_marks)
print("Average:", average)

# Conditions
if average >= 90:
    print("Grade: A")
elif average >= 75:
    print("Grade: B")
elif average >= 50:
    print("Grade: C")
else:
    print("Grade: Fail")

# While Loop
print("\nCountdown:")
count = 5

while count >= 1:
    print(count)
    count -= 1

print("Calculation Completed!")
