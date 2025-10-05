from studentsdata import students, courses

class Student:
    def __init__(self):
        self.students = students
        self.courses = courses

    def add_student(self):
        if len(self.students) >= 8:
            print("Cannot add more than 8 students!!")
        else:
            sid = int(input("Enter student ID: "))

            for student in self.students:
                if student["id"] == sid:
                    print(f"Student with {sid} already exists!!")
                    return

            name = input("Enter student Name:---")
            course = input("Enter course:--- ").upper()

            if course in self.courses:
                marks = int(input("Enter marks:---"))
                self.students.append({"id": sid, "name": name, "course": course, "marks": marks})
                print("Student added successfully!!!")
            else:
                print("Invalid Course name!")

    def view_students(self):
        if not self.students:
            print("No students found.")
            return

        print("ID\tName\t\tCourse\tMarks")
        print("----------------------------------")
        for student in self.students:
            print("ID:", student["id"], "Name:", student["name"], "Course:", student["course"], "Marks:", student["marks"])
        print("----------------------------------")

    def search_student(self):
        if not self.students:
            print("No students found.")
            return

        choice = input("Search by ID or Name? (id/name): ").lower()

        if choice == "id":
            sid = int(input("Enter Student ID: "))
            for student in self.students:
                if student["id"] == sid:
                    print("Student Found:")
                    print("ID:", student["id"], "Name:", student["name"], "Course:", student["course"], "Marks:", student["marks"])
                    return
            print("Student not found.")

        elif choice == "name":
            name = input("Enter Student Name: ").strip().lower()
            for student in self.students:
                if student["name"].lower() == name:
                    print("Student Found:")
                    print("ID:", student["id"], "Name:", student["name"], "Course:", student["course"], "Marks:", student["marks"])
                    return
            print("Student not found.")

        else:
            print("Invalid choice. Please enter 'id' or 'name'.")

    def update_student(self):
        if not self.students:
            print("No students found.")
            return

        sid = int(input("Enter Student ID to Update: "))
        for student in self.students:
            if student["id"] == sid:
                print("Current Details -> Name:", student["name"], ", Course:", student["course"], ", Marks:", student["marks"])
                choice = input("What do you want to update? (course/marks): ").lower()

                if choice == "course":
                    new_course = input("Enter new course (CS/ECE/IT/MECH/CIVIL): ").upper()
                    if new_course in self.courses:  # ✅ fixed (was self.valid_courses)
                        student["course"] = new_course
                        print("Course updated successfully.")
                    else:
                        print("Invalid course.")
                    return

                elif choice == "marks":
                    new_marks = int(input("Enter new marks: "))
                    student["marks"] = new_marks
                    print("Marks updated successfully.")
                    return

                else:
                    print("Invalid choice.")
                    return

        print("Student not found.")

    def delete_student(self):
        if not self.students:
            print("No students found.")
            return

        sid = int(input("Enter Student ID to Delete: "))
        for student in self.students:
            if student["id"] == sid:
                self.students.remove(student)
                print("Student deleted successfully.")
                return

        print("Student not found.")
