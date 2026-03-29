import json

# Read JSON file
with open("students.json", "r") as file:
    data = json.load(file)

# Print data
print("Student Data:")
for student in data:
    print(student)