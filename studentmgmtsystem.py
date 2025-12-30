class StudentManagementSystem:
    def __init__(self):
        self.students = []

    def add_student(self):
        student = {
            "id": input("Enter Student ID: "),
            "name": input("Enter Student Name: "),
            "age": input("Enter Student Age: "),
            "course": input("Enter Student Course: ")
        }
        self.students.append(student)
        print("Student added successfully")

    def view_students(self):
        if not self.students:
            print("No students found")
            return

        print("\n--- Student List ---")
        for student in self.students:
            print(
                f"ID: {student['id']}, "
                f"Name: {student['name']}, "
                f"Age: {student['age']}, "
                f"Course: {student['course']}"
            )

    def search_student(self):
        key = input("Enter Student ID or Name: ").lower()
        found = False

        for student in self.students:
            if student["id"] == key or student["name"].lower() == key:
                print(student)
                found = True

        if not found:
            print("Student not found")

    def update_student(self):
        student_id = input("Enter Student ID to update: ")

        for student in self.students:
            if student["id"] == student_id:
                student["name"] = input("Enter new name: ")
                student["age"] = input("Enter new age: ")
                student["course"] = input("Enter new course: ")
                print("Student updated successfully")
                return

        print("Student not found")

    def delete_student(self):
        student_id = input("Enter Student ID to delete: ")

        for student in self.students:
            if student["id"] == student_id:
                self.students.remove(student)
                print("Student deleted successfully")
                return

        print("Student not found")

    def menu(self):
        while True:
            print("\n--- Student Management System ---")
            print("1. Add Student")
            print("2. View Students")
            print("3. Search Student")
            print("4. Update Student")
            print("5. Delete Student")
            print("6. Exit")

            choice = input("Enter your choice: ")

            if choice == "1":
                self.add_student()
            elif choice == "2":
                self.view_students()
            elif choice == "3":
                self.search_student()
            elif choice == "4":
                self.update_student()
            elif choice == "5":
                self.delete_student()
            elif choice == "6":
                print("Exiting Application")
                break
            else:
                print("Invalid choice")


# ---- Single Object Creation ----
sms = StudentManagementSystem()
sms.menu()
