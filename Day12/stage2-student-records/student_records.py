
students = []

def add_student():
    print("\n----- ADD STUDENT -----")

    roll_no = input("Enter roll number: ").strip()

  
    for student in students:
        if student["roll_no"] == roll_no:
            print("Error: Roll number already exists!")
            return

    name = input("Enter student name: ").strip()

    if not name:
        print("Name cannot be empty!")
        return

    marks = []

   
    for i in range(1, 4):
        while True:
            try:
                mark = float(input(f"Enter marks for subject {i}: "))

                if 0 <= mark <= 100:
                    marks.append(mark)
                    break
                else:
                    print("Marks must be between 0 and 100.")

            except ValueError:
                print("Invalid input! Please enter a number.")

    student = {
        "roll_no": roll_no,
        "name": name,
        "marks": marks
    }

    students.append(student)
    print("Student added successfully!")

def view_students():
    print("\n----- ALL STUDENTS -----")

    if not students:
        print("No student records found!")
        return

    print(f"{'Roll No':<12}{'Name':<20}{'Subject 1':<12}{'Subject 2':<12}{'Subject 3':<12}")

    print("-" * 68)

    for student in students:
        print(
            f"{student['roll_no']:<12}"
            f"{student['name']:<20}"
            f"{student['marks'][0]:<12.2f}"
            f"{student['marks'][1]:<12.2f}"
            f"{student['marks'][2]:<12.2f}"
        )

def search_student():
    print("\n----- SEARCH STUDENT -----")
    print("1. Search by Roll Number")
    print("2. Search by Name")

    choice = input("Enter your choice: ").strip()

    if choice == "1":
        roll_no = input("Enter roll number: ").strip()

        for student in students:
            if student["roll_no"] == roll_no:
                print("Student found:", student)
                return

    elif choice == "2":
        name = input("Enter student name: ").strip().lower()

        for student in students:
            if student["name"].lower() == name:
                print("Student found:", student)
                return

    else:
        print("Invalid search choice!")
        return

    print("Student not found!")

def update_marks():
    print("\n----- UPDATE MARKS -----")

    roll_no = input("Enter roll number: ").strip()

    for student in students:
        if student["roll_no"] == roll_no:

            print("Current marks:", student["marks"])

            for i in range(3):
                while True:
                    try:
                        mark = float(
                            input(f"Enter new marks for subject {i + 1}: ")
                        )

                        if 0 <= mark <= 100:
                            student["marks"][i] = mark
                            break
                        else:
                            print("Marks must be between 0 and 100.")

                    except ValueError:
                        print("Invalid input! Enter a valid number.")

            print("Marks updated successfully!")
            return

    print("Student not found!")

def delete_student():
    print("\n----- DELETE STUDENT -----")

    roll_no = input("Enter roll number: ").strip()

    for student in students:
        if student["roll_no"] == roll_no:
            students.remove(student)
            print("Student deleted successfully!")
            return

    print("Student not found!")

def show_class_statistics():
    print("\n----- CLASS STATISTICS -----")

    if not students:
        print("No student records available!")
        return

    topper = max(
        students,
        key=lambda student: sum(student["marks"])
    )

    total_marks = sum(
        sum(student["marks"]) for student in students
    )

    class_average = total_marks / (len(students) * 3)

    print("Class Topper:", topper["name"])
    print("Roll Number:", topper["roll_no"])
    print("Total Marks:", sum(topper["marks"]))
    print(f"Class Average: {class_average:.2f}")


def main():
    while True:
        print("\n===== STUDENT RECORDS MANAGER =====")
        print("1. Add Student")
        print("2. View All Students")
        print("3. Search Student")
        print("4. Update Marks")
        print("5. Delete Student")
        print("6. Show Class Topper and Class Average")
        print("7. Exit")

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            add_student()

        elif choice == "2":
            view_students()

        elif choice == "3":
            search_student()

        elif choice == "4":
            update_marks()

        elif choice == "5":
            delete_student()

        elif choice == "6":
            show_class_statistics()

        elif choice == "7":
            print("Thank you for using Student Records Manager!")
            break

        else:
            print("Invalid choice! Please enter a number from 1 to 7.")

if __name__ == "__main__":
    main()
