
names = ["Aman", "Riya", "Kanishtha", "Rahul"]
marks = [85, 95, 90, 75]

students = list(zip(names, marks))

ranked_students = sorted(
    students,
    key=lambda student: student[1],
    reverse=True
)

print("Student Rankings:")

for name, mark in ranked_students:
    print(name, "-", mark)
