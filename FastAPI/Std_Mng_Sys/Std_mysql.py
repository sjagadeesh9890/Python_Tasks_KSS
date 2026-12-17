# ============================================================
# FastAPI STUDENT MANAGEMENT SYSTEM (CRUD) - MySQL Version
# pip install fastapi uvicorn sqlalchemy "pymysql[rsa]"
# ============================================================

from fastapi import FastAPI, HTTPException, Depends
from pydantic import BaseModel
from sqlalchemy import create_engine, Column, Integer, String
from sqlalchemy.orm import declarative_base, sessionmaker, Session


# ------------------------------------------------------------
# App
# ------------------------------------------------------------

app = FastAPI(title="Student Management System")


# ------------------------------------------------------------
# MySQL Configuration
# ------------------------------------------------------------

DATABASE_URL = "mysql+pymysql://root:jagadeesh12@localhost:3306/student_db"

engine = create_engine(DATABASE_URL)

SessionLocal = sessionmaker(bind=engine)

Base = declarative_base()


# ------------------------------------------------------------
# Table Model
# ------------------------------------------------------------

class StudentDB(Base):
    __tablename__ = "students"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False)
    age = Column(Integer, nullable=False)
    course = Column(String(100), nullable=False)


# Create table
Base.metadata.create_all(bind=engine)


# ------------------------------------------------------------
# Schema (Pydantic)
# ------------------------------------------------------------

class Student(BaseModel):
    id: int
    name: str
    age: int
    course: str

    model_config = {"from_attributes": True}


# ------------------------------------------------------------
# DB Dependency
# ------------------------------------------------------------

def get_db():
    db = SessionLocal()

    try:
        yield db
    finally:
        db.close()


# ------------------------------------------------------------
# HOME
# ------------------------------------------------------------

@app.get("/")
def home():
    return {"message": "FastAPI + MySQL Student Management System"}


# ------------------------------------------------------------
# CREATE
# ------------------------------------------------------------

@app.post("/students")
def create_student(student: Student, db: Session = Depends(get_db)):

    existing = db.query(StudentDB).filter(
        StudentDB.id == student.id
    ).first()

    if existing:
        raise HTTPException(
            status_code=400,
            detail="ID already exists"
        )

    new_student = StudentDB(
        id=student.id,
        name=student.name,
        age=student.age,
        course=student.course
    )

    db.add(new_student)
    db.commit()
    db.refresh(new_student)

    return {
        "message": "Created",
        "data": new_student
    }


# ------------------------------------------------------------
# READ ALL
# ------------------------------------------------------------

@app.get("/students")
def get_all(db: Session = Depends(get_db)):

    students = db.query(StudentDB).all()

    return {
        "count": len(students),
        "data": students
    }


# ------------------------------------------------------------
# READ ONE
# ------------------------------------------------------------

@app.get("/students/{student_id}")
def get_one(student_id: int, db: Session = Depends(get_db)):

    student = db.query(StudentDB).filter(
        StudentDB.id == student_id
    ).first()

    if not student:
        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )

    return student


# ------------------------------------------------------------
# UPDATE
# ------------------------------------------------------------

@app.put("/students/{student_id}")
def update(
    student_id: int,
    updated: Student,
    db: Session = Depends(get_db)
):

    student = db.query(StudentDB).filter(
        StudentDB.id == student_id
    ).first()

    if not student:
        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )

    if updated.id != student_id:
        raise HTTPException(
            status_code=400,
            detail="Student ID mismatch"
        )

    student.name = updated.name
    student.age = updated.age
    student.course = updated.course

    db.commit()
    db.refresh(student)

    return {
        "message": "Updated",
        "data": student
    }


# ------------------------------------------------------------
# DELETE
# ------------------------------------------------------------

@app.delete("/students/{student_id}")
def delete(student_id: int, db: Session = Depends(get_db)):

    student = db.query(StudentDB).filter(
        StudentDB.id == student_id
    ).first()

    if not student:
        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )

    db.delete(student)
    db.commit()

    return {
        "message": "Deleted"
    }