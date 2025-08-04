students = [] 

while True:
    print("Student Portal")
    print("1. Add Student")
    print("2. View All Students")
    print("3. Search Student")
    print("4. Delete Student")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        roll = input("Enter roll number: ")
        name = input("Enter student name: ")
        marks = input("Enter marks: ")
        students.append([roll, name, marks])
        print("Student added successfully!")

    elif choice == "2":
        if students:
            print("\n--- All Students ---")
            for s in students:
                print("Roll:", s[0], "| Name:", s[1], "| Marks:", s[2])
        else:
            print("No students found.")

    
    elif choice == "3":
        roll = input("Enter roll number to search: ")
        found = False
        for s in students:
            if s[0] == roll:
                print("Student found → Name:", s[1], "| Marks:", s[2])
                found = True
                break
        if not found:
            print("Student not found.")

    elif choice == "4":
        roll = input("Enter roll number to delete: ")
        deleted = False
        for s in students:
            if s[0] == roll:
                students.remove(s)
                print("Student deleted!")
                deleted = True
                break
        if not deleted:
            print("Student not found.")

    elif choice == "5":
        print("Exiting Student Portal...")
        break

    else:
        print("Invalid choice! Please try again.")
