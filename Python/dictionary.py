import json

student_dict = {
    "id": 4,
    "name": "David",
    "age": 22,
    "grade": "B"
}

# Convert dictionary to JSON and store
with open("single_student.json", "w") as file:
    json.dump(student_dict, file, indent=4)

print("Dictionary converted to JSON and saved.")