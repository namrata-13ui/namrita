# Create a set of 6 students (with duplicates)
students = {"Rahul", "Priya", "Aman", "Rahul", "Neha", "Aman"}

# Print set (duplicates removed automatically)
print("Students Set:", students)

# Add 2 new students
students.add("Suresh")
students.add("Kavita")

print("After adding new students:", students)


# Create dictionary of 4 students with marks
marks = {
    "Rahul": 85,
    "Priya": 72,
    "Aman": 55,
    "Neha": 60
}

# Loop through dictionary and print result
for student, mark in marks.items():
    if mark >= 75:
        print(student, "-> Distinction")
    elif mark >= 60:
        print(student, "-> Pass")
    else:
        print(student, "-> Fail")