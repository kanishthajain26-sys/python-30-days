students = {
    "student1": {
        "name": "Aman",
        "marks": [80, 85, 90]
    },

    "student2": {
        "name": "Riya",
        "marks": [75, 80, 85]
    },

    "student3": {
        "name": "Kanishtha",
        "marks": [90, 95, 85]
    }
}

for student_id, details in students.items():

    name = details["name"]
    marks = details["marks"]

    total = sum(marks)
    average = total / len(marks)

    print("\nStudent Name:", name)
    print("Marks:", marks)
    print("Total Marks:", total)
    print("Average Marks:", average)