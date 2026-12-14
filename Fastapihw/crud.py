from sqlalchemy.orm import Session
import models
import schemas

def create_student(db: Session, student: schemas.StudentCreate):
    db_students = models.Students(
        Student_id=student.Student_id,
        student_name=student.student_name,
        Gender=student.Gender,
        City=student.City,
    )
    db.add(db_students)
    db.commit()
    db.refresh(db_students)
    return db_students

def get_students(db:Session):
    return db.query(models.students).all
def get_students_by_id(db:Session, Std_id:int):
    return(
        db.query(models.students)
        .filter(models.students.Student_ID==Std_id)
        .first()
    )
def update_students(
        db:Session,
        std_id: int,
        students: schemas.StudentCreate,
    
):
    db_student = (
        db.query(models.students)
        .filter(models.students.Student_ID==std_id)

    )

    if db_student:
        db_student.Student_ID = students.Student_ID
        db_student.student_name = students.student_name
        db_student.gender = students.gender
        db.commit()
        db.refresh(db_student)

    return db_student

def delete_student(db:Session, std_id: int):
    db_students = (
        db.query(models.students)
        filter(models.students.Student_ID == std_id)
        .first()
    )
    if db_students:
        db.delete(db_students)
        db.commit()
    return db_students