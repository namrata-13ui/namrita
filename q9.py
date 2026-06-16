import json

# Step 1: Create list of 4 students
students = [
    {"name": "Rahul", "age": 20, "city": "Bhopal", "course": "B.Tech", "marks": 85},
    {"name": "Priya", "age": 19, "city": "Indore", "course": "BCA", "marks": 72},
    {"name": "Aman", "age": 21, "city": "Delhi", "course": "B.Tech", "marks": 55},
    {"name": "Neha", "age": 20, "city": "Mumbai", "course": "BSc", "marks": 90}
]

# Step 2: Save to JSON file with indent=4
filename = "students.json"

with open(filename, "w") as file:
    json.dump(students, file, indent=4)

# Step 3: Read the file back
with open(filename, "r") as file:
    data = json.load(file)

# Step 4: Print students with marks > 70
print("Students with marks > 70:")
for student in data:
    if student["marks"] > 70:
        print(student)

# Step 5: Print total number of students
print("\nTotal number of students:", len(data))