
# Write information into a file
with open("college.txt", "w") as file:
    file.write("Welcome to College FAQ Helper!\n")
    file.write("Library timings: 8:30 AM to 4 PM\n")
    file.write("Attendance required: 75 percent")

# Read information from the file
with open("college.txt", "r") as file:
    content = file.read()

print("College Information:")
print(content)
