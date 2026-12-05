from pydantic import BaseModel, EmailStr, Field

# pip install 'pydantic[email]'
class StudentRegistration(BaseModel):
    name: str = Field(min_length=3, max_length=30)
    email: EmailStr
    age: int = Field(gt=18)


student = StudentRegistration(name="Aarav", email="aarav@example.com", age=17)
print(student.model_dump())