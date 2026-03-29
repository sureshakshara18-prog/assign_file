import json

students = [
    {"id": 1, "name": "Alice", "age": 20, "grade": "A"},
    {"id": 2, "name": "Bob", "age": 21, "grade": "B"},
    {"id": 3, "name": "Charlie", "age": 19, "grade": "A"}
]

# Write to JSON file
with open("students.json", "w") as file:
    json.dump(students, file, indent=4)

print("JSON file created successfully.")