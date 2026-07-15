from student import Student

students = []


def add_student():
    roll = int(input("Enter Roll Number: "))

    for s in students:
        if s.roll_no == roll:
            print("Roll Number already exists.")
            return

    name = input("Enter Name: ")
    marks = float(input("Enter Marks: "))

    if marks < 0 or marks > 100:
        print("Marks should be between 0 and 100")
        return

    student = Student(roll, name, marks)
    students.append(student)

    print("Student Added Successfully")


def view_students():
    if len(students) == 0:
        print("No Students Found")
        return

    for s in students:
        s.display()


def search_student():
    roll = int(input("Enter Roll Number: "))

    for s in students:
        if s.roll_no == roll:
            s.display()
            return

    print("Student Not Found")


def update_marks():
    roll = int(input("Enter Roll Number: "))

    for s in students:
        if s.roll_no == roll:
            marks = float(input("Enter New Marks: "))

            if marks < 0 or marks > 100:
                print("Invalid Marks")
                return

            s.marks = marks
            print("Marks Updated Successfully")
            return

    print("Student Not Found")


def delete_student():
    roll = int(input("Enter Roll Number: "))

    for s in students:
        if s.roll_no == roll:
            students.remove(s)
            Student.total_students -= 1
            print("Student Deleted Successfully")
            return

    print("Student Not Found")


def show_topper():
    if len(students) == 0:
        print("No Students Found")
        return

    topper = students[0]

    for s in students:
        if s.marks > topper.marks:
            topper = s

    print("\nTopper Details")
    topper.display()


def menu():
    while True:
        print("\n==============================")
        print(" Student Management System")
        print("==============================")
        print("1. Add Student")
        print("2. View Students")
        print("3. Search Student")
        print("4. Update Marks")
        print("5. Delete Student")
        print("6. Show Topper")
        print("7. Exit")

        choice = int(input("Enter your choice: "))

        if choice == 1:
            add_student()

        elif choice == 2:
            view_students()

        elif choice == 3:
            search_student()

        elif choice == 4:
            update_marks()

        elif choice == 5:
            delete_student()

        elif choice == 6:
            show_topper()

        elif choice == 7:
            print("Thank You")
            break

        else:
            print("Invalid Choice")


if __name__ == "__main__":
    menu()