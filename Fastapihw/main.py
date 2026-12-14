from fastapi import FastApi, Depends, HTTPException
from sqlalchemy.orm import Session
import models
import schemas
import crud

from database import engine, SessionLocal
app = FastApi()
models.Base.metadata.create_all(bind=engine)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.post("/students/",
          reponse_model= schemas.StudentResponse)
def create_student(
    student: schemas.StudentCreate,
    db: Session = Depends(get_db)):
    return crud.create_student(db, student)