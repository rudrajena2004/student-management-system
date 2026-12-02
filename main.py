import json



class Student:

    def __init__(self, sid, name, age, course, marks):
        self.sid = sid
        self.name = name
        self.age = age
        self.course = course
        self.marks = marks

    def calculate_grade(self):

        if self.marks >= 90:
            return "A+"
        elif self.marks >= 80:
            return "A"
        elif self.marks >= 70:
            return "B"
        elif self.marks >= 60:
            return "C"
        elif self.marks >= 40:
            return "D"
        else:
            return "Fail"

    def display(self):

        print("\n----------------------------")
        print("Student ID:", self.sid)
        print("Name:", self.name)
        print("Age:", self.age)
        print("Course:", self.course)
        print("Marks:", self.marks)
        print("Grade:", self.calculate_grade())
        print("----------------------------")

    def to_dict(self):

        return {
            "sid": self.sid,
            "name": self.name,
            "age": self.age,
            "course": self.course,
            "marks": self.marks
        }


class StudentManagement:

    def __init__(self):

        self.students = []
        self.file_name = "students.json"
        self.load_students()

    # LOAD STUDENTS

    def load_students(self):

        try:
            with open(self.file_name, "r") as file:
                data = json.load(file)

                for item in data:
                    student = Student(
                        item["sid"],
                        item["name"],
                        item["age"],
                        item["course"],
                        item["marks"]
                    )
                    self.students.append(student)

        except FileNotFoundError:
            pass

        except (json.JSONDecodeError, KeyError, TypeError):
            print("Invalid student data file!")

    # SAVE STUDENTS

    def save_students(self):

        data = []

        for student in self.students:
            data.append(student.to_dict())

        try:
            with open(self.file_name, "w") as file:
                json.dump(data, file, indent=4)

        except OSError:
            print("Unable to save student records!")

    # FIND STUDENT

    def find_student(self, sid):

        for student in self.students:
            if student.sid == sid:
                return student

        return None

    # ADD STUDENT

    def add_student(self):

        print("\n--- ADD STUDENT ---")

        sid = input("Enter Student ID: ").strip()

        if not sid:
            print("ID cannot be empty!")
            return

        if self.find_student(sid):
            print("Student ID already exists!")
            return

        name = input("Enter Name: ").strip()

        try:
            age = int(input("Enter Age: "))
            course = input("Enter Course: ").strip()
            marks = float(input("Enter Marks: "))

            if not name or not course:
                print("Name and course are required!")
                return

            if age < 3 or age > 100:
                print("Invalid age!")
                return

            if marks < 0 or marks > 100:
                print("Marks must be between 0 and 100!")
                return

            student = Student(sid, name, age, course, marks)

            self.students.append(student)
            self.save_students()

            print("Student Added Successfully!")

        except ValueError:
            print("Please enter valid data!")

    # VIEW STUDENTS

    def view_students(self):

        print("\n--- ALL STUDENTS ---")

        if not self.students:
            print("No Records Found!")
            return

        for student in self.students:
            student.display()

    # SEARCH STUDENT

    def search_student(self):

        sid = input("Enter Student ID: ").strip()

        student = self.find_student(sid)

        if student:
            student.display()
        else:
            print("Student Not Found!")

    # UPDATE STUDENT

    def update_student(self):

        sid = input("Enter Student ID: ").strip()

        student = self.find_student(sid)

        if student:

            try:
                name = input("Enter New Name: ").strip()
                age = int(input("Enter New Age: "))
                course = input("Enter New Course: ").strip()
                marks = float(input("Enter New Marks: "))

                if not name or not course:
                    print("Name and course are required!")
                    return

                if age < 3 or age > 100 or marks < 0 or marks > 100:
                    print("Invalid age or marks!")
                    return

                student.name = name
                student.age = age
                student.course = course
                student.marks = marks

                self.save_students()

                print("Student Updated Successfully!")

            except ValueError:
                print("Invalid Input!")

        else:
            print("Student Not Found!")

    # DELETE STUDENT

    def delete_student(self):

        sid = input("Enter Student ID: ").strip()

        student = self.find_student(sid)

        if student:

            confirm = input("Confirm Delete (yes/no): ").lower()

            if confirm == "yes":
                self.students.remove(student)
                self.save_students()
                print("Student Deleted Successfully!")
            else:
                print("Delete Cancelled!")

        else:
            print("Student Not Found!")

    # SORT STUDENTS

    def sort_students(self):

        print("1. Sort By Name")
        print("2. Sort By Marks")

        choice = input("Enter Choice: ")

        if choice == "1":
            result = sorted(
                self.students,
                key=lambda s: s.name.lower()
            )

        elif choice == "2":
            result = sorted(
                self.students,
                key=lambda s: s.marks,
                reverse=True
            )

        else:
            print("Invalid Choice!")
            return

        for student in result:
            student.display()

    # STUDENT REPORT

    def student_report(self):

        if not self.students:
            print("No Records Found!")
            return

        total = len(self.students)

        average = sum(s.marks for s in self.students) / total

        topper = max(
            self.students,
            key=lambda s: s.marks
        )

        print("\n--- STUDENT REPORT ---")
        print("Total Students:", total)
        print("Average Marks:", round(average, 2))
        print("Topper:", topper.name)
        print("Topper Marks:", topper.marks)

    # MAIN MENU

    def menu(self):

        while True:

            print("\n================================")
            print("      STUDENT MANAGEMENT")
            print("================================")
            print("1. Add Student")
            print("2. View Students")
            print("3. Search Student")
            print("4. Update Student")
            print("5. Delete Student")
            print("6. Sort Students")
            print("7. Student Report")
            print("8. Exit")
            print("================================")

            choice = input("Enter Your Choice: ")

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
                self.sort_students()

            elif choice == "7":
                self.student_report()

            elif choice == "8":
                print("Thank You!")
                break

            else:
                print("Invalid Choice!")


# PROGRAM START

if __name__ == "__main__":

    obj = StudentManagement()
    obj.menu()