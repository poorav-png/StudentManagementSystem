students = {}

while True:
    print("\n===== Student Management System =====")
    print("1. Add Student")
    print("2. View Students")
    print("3. Rename Student")
    print("4. Delete Student")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        roll_no = input("Enter Roll Number: ")
        name = input("Enter Student Name: ")

        students[roll_no] = name
        print("Student added successfully!")

    elif choice == "2":
        if len(students) == 0:
            print("No students found.")
        else:
            print("\nStudent Records:")
            for roll_no, name in students.items():
                print("Roll No:", roll_no, "| Name:", name)

    elif choice == "3":
        roll_no = input("Enter Roll Number: ")

        if roll_no in students:
            new_name = input("Enter New Name: ")
            students[roll_no] = new_name
            print("Student name updated successfully!")
        else:
            print("Student not found.")

    elif choice == "4":
        roll_no = input("Enter Roll Number to Delete: ")

        if roll_no in students:
            del students[roll_no]
            print("Student deleted successfully!")
        else:
            print("Student not found.")

    elif choice == "5":
        print("Program Ended")
        break

    else:
        print("Invalid Choice")