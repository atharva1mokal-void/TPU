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
   system.add_student("Void", 17, 82) 
   system.add_student("Red", 1, 90)
   student = system.find_student_by_roll_number(17)
   student.display_info() if student else print("Student not found.")
#    system.display_all_students()

if __name__=="__main__":
    main()