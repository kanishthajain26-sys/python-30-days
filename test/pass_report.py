marks = []

for i in range(1, 6):
    mark = float(input(f"Enter marks of student {i}: "))
    marks.append(mark)

passed_students = []

for mark in marks:
    if mark >= 40:
        passed_students.append(mark)

print("Number of students passed:", len(passed_students))

if len(passed_students) > 0:
    average = sum(passed_students) / len(passed_students)
    print(f"Average marks of passed students: {average:.2f}")
else:
    print("No students passed.")