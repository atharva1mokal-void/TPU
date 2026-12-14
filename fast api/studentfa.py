from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()


# Define Student model
class Student(BaseModel):
    roll_no: int
    name: str
    std: int
    marks: float


# Temporary storage (using list instead of dictionary)
students = []


# CREATE
@app.post("/students/")
async def create_student(student: Student):
    for s in students:
        if s.roll_no == student.roll_no:
            return {"error": "Student with this roll_no already exists"}
    students.append(student)
    return {"message": "Student added", "student": student}


# READ ALL
@app.get("/students/")
async def read_all_students():
    return students


# UPDATE
@app.put("/students/{roll_no}")
async def update_student(roll_no: int, student: Student):
    for index, s in enumerate(students):
        if s.roll_no == roll_no:
            students[index] = student
            return {"message": "Student updated", "student": student}
    return {"error": "Student not found"}


# DELETE
@app.delete("/students/{roll_no}")
async def delete_student(roll_no: int):
    for index, s in enumerate(students):
        if s.roll_no == roll_no:
            deleted_student = students.pop(index)
            return {"message": "Student deleted", "student": deleted_student}
    return {"error": "Student not found"}