
# Create a list
topics = ["Library", "Bus Pass", "Exams", "Attendance"]

# Display the complete list
print("College FAQ Topics:")
print(topics)

# Access individual items
print("First topic:", topics[0])
print("Second topic:", topics[1])

# Add a new topic
topics.append("Hostel")

print("Updated topics:", topics)

# Loop through the list
for topic in topics:
    print("Topic:", topic)
