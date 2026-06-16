import os

filename = "employees.txt"

# Step 1: Create and write 5 employees
with open(filename, "w") as file:
    file.write("Rahul,50000\n")
    file.write("Priya,60000\n")
    file.write("Aman,45000\n")
    file.write("Neha,70000\n")
    file.write("Rohan,55000\n")

# Step 2: Read and print file
print("Initial Employee Data:")
with open(filename, "r") as file:
    print(file.read())


# Step 3: Append 2 more employees
with open(filename, "a") as file:
    file.write("Suresh,65000\n")
    file.write("Kavita,48000\n")

# Step 4: Read and print updated file
print("Updated Employee Data:")
with open(filename, "r") as file:
    print(file.read())


# Step 5: Check if file exists
if os.path.exists(filename):
    print("File exists:", filename)
else:
    print("File does not exist")


# Step 6: Delete file
os.remove(filename)
print("File deleted successfully")
