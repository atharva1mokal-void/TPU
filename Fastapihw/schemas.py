from pydantic import BaseModel


class StudentCreate(BaseModel):
    FirstName: str
    Email: str
    Salary: float


class StudentResponse(StudentCreate):
    StudentID: int
    #model_config = ConfigDict(from_attributes=T  
    class Config:
        from_attributes = True