# File Handling Operations - Part 1

# Create and write into file
file = open("student.txt", "w")

file.write("Name: Rahul\n")
file.write("Class: 9\n")
file.write("Subject: Python\n")

file.close()

print("File created and data written successfully!\n")

# Read the file
file = open("student.txt", "r")

data = file.read()

print("File Content:")
print(data)

file.close()