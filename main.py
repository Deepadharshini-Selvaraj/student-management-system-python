print("==================================")
print("STUDENTS MANAGEMENT SYSTEM")
print("==================================")
print("1. Add Student")
print("2. View Students")
print("3. search Student")
print("4. Delete Student")
print("5. Exit")

def add_student():

    # Student ID validation
    while True:
        student_id = input("Enter Student ID: ").strip()

        if not student_id.isdigit():
            print("Student ID must contain numbers only!")
        else:
            break

    with open("students.csv", "r") as file:
        for line in file:
            data = line.strip().split(",")

            if data[0] == student_id:
                print("Student ID already exists!")
                return

    # Name validation
    while True:
        name = input("Enter Student Name: ").strip()

        if name == "":
            print("Name cannot be empty!")
        elif not name.replace(" ", "").isalpha():
            print("Name must contain letters only!")
        else:
            break

    # Age validation
    while True:
        age = input("Enter Age: ").strip()

        if not age.isdigit():
            print("Age must contain numbers only!")
        elif int(age) <= 0:
            print("Age must be greater than zero!")
        else:
            break

    # Course validation
    while True:
        course = input("Enter Course: ").strip()

        if course == "":
            print("Course cannot be empty!")
        elif not any(char.isalpha() for char in course):
            print("Please enter a valid course name!")
        else:
            break

    with open("students.csv", "a") as file:
        file.write(f"{student_id},{name},{age},{course}\n")

    print("Student added successfully!")


def view_students():
    print("\n========== STUDENT DETAILS ==========")

    with open("students.csv", "r") as file:
        print("ID\tName\tAge\tCourse")
        print("------------------------------------")

        found = False

        for line in file:
            data = line.strip().split(",")

            if len(data) == 4:
                print(f"{data[0]}\t{data[1]}\t{data[2]}\t{data[3]}")
                found = True

        if found == False:
            print("No students found!")

    print("------------------------------------")


def search_student():
    student_id = input("Enter Student ID to search: ")
    found = False

    with open("students.csv", "r") as file:
        for line in file:
            data = line.strip().split(",")

            if data[0] == student_id:
                print("Student Found!")
                print("ID:", data[0])
                print("Name:", data[1])
                print("Age:", data[2])
                print("Course:", data[3])
                found = True
                break

    if found == False:
        print("Student not found!")

def delete_student():
    student_id = input("Enter Student ID to delete: ")
    found = False

    with open("students.csv", "r") as file:
        lines = file.readlines()

    with open("students.csv", "w") as file:
        for line in lines:
            data = line.strip().split(",")

            if data[0] == student_id:
                found = True
            else:
                file.write(line)

    if found:
        print("Student deleted successfully!")
    else:
        print("Student not found!")

while True:
    choice = input("enter your choice:")
    if choice == "1":
        if choice == "1":
         add_student()
    elif choice == "2":
         view_students()
    elif choice == "3":
        search_student()
    elif choice == "4":
        delete_student()
    elif choice == "5":
        print("Exiting...")
        break
