from sqlalchemy import Column, Integer, String, Float
from database import Base


class students(Base):
    __tablename__ = "students"

    Student_ID = Column(Integer, primary_key=True)
    student_name = Column(String(50))
    Gender = Column(String(50))
    City =  Column(String(50))