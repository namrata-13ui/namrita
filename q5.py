try:
    # Ask user for filename
    filename = input("Enter filename: ")

    # Open and read file
    with open(filename, "r") as file:
        lines = file.readlines()

        # Check if file is empty
        if len(lines) == 0:
            print("File is empty!")
        else:
            print("Total number of lines:", len(lines))

# If file does not exist
except FileNotFoundError:
    print("File does not exist!")

# Finally block
finally:
    print("Operation complete!")