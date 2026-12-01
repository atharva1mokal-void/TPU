class Student:
    def __init__(self, name, roll_number, marks):
        self.name = name
        self.roll_number = roll_number
        self.marks = marks

    def display_info(self):
        print("Name:", self.name)
        print("Roll Number:", self.roll_number)
        print("Marks:", self.marks)


class StudentManagementSystem:
    def __init__(self):
        self.students = []

    def add_student(self, name, roll_number, marks):
        student = Student(name, roll_number, marks)
        self.students.append(student)
        return True

    def display_all_students(self):
        for student in self.students:
            student.display_info()

    def find_student_by_roll_number(self, roll_number):
        for student in self.students:
            if student.roll_number == roll_number:
                return student
        return None


def main():
    system = StudentManagementSystem()

    while True:
        print("""
Student Management System
1. Add Student
2. Display All Students
3. Find Student by Roll Number
4. Exit
""")
        choice = input("Enter your choice (1-4): ").strip()

        if choice == "1":
            name = input("Enter student name: ")
            roll_number = int(input("Enter roll number: "))
            marks = float(input("Enter marks: "))
            system.add_student(name, roll_number, marks)
        elif choice == "2":
            system.display_all_students()
        elif choice == "3":
            roll_number = int(input("Enter roll number: "))
            student = system.find_student_by_roll_number(roll_number)
            student.display_info() if student else print("Student not found.")
        elif choice == "4":
            print("Exiting...")
            break
        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()