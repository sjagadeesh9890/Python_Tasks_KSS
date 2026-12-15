from pathlib import Path

from fastapi import Depends, FastAPI, HTTPException
from pydantic import BaseModel, ConfigDict
from sqlalchemy import Column, Integer, String, create_engine
from sqlalchemy.orm import Session, declarative_base, sessionmaker

app = FastAPI(title="Student Management with SQLite")

# Store students.db in the same folder as this Python file.
database_path = Path(__file__).resolve().parent / "students.db"
engine = create_engine(
    f"sqlite:///{database_path}",
    connect_args={"check_same_thread": False},
)
SessionLocal = sessionmaker(bind=engine)
Base = declarative_base()


# SQLite table
class StudentDB(Base):
    __tablename__ = "students"

    id = Column(Integer, primary_key=True)
    name = Column(String, nullable=False)
    age = Column(Integer, nullable=False)
    course = Column(String, nullable=False)
    marks = Column(Integer, nullable=False)


Base.metadata.create_all(bind=engine)


# Fields sent in POST and PUT requests
class StudentInput(BaseModel):
    name: str
    age: int
    course: str
    marks: int


# Fields returned by the API, including the database ID
class StudentOutput(StudentInput):
    model_config = ConfigDict(from_attributes=True)

    id: int


def get_db():
    with SessionLocal() as db:
        yield db


@app.get("/")
def home():
    return {"message": "Student Management API with SQLite is running"}


@app.post("/students", status_code=201)
def add_student(student: StudentInput, db: Session = Depends(get_db)):
    new_student = StudentDB(**student.model_dump())
    db.add(new_student)
    db.commit()
    return {"message": "Student added successfully"}


@app.get("/students", response_model=list[StudentOutput])
def get_all_students(db: Session = Depends(get_db)):
    return db.query(StudentDB).order_by(StudentDB.id).all()


@app.get("/students/{id}", response_model=StudentOutput)
def get_student(id: int, db: Session = Depends(get_db)):
    student = db.get(StudentDB, id)
    if student is None:
        raise HTTPException(status_code=404, detail="Student not found")
    return student


@app.put("/students/{id}")
def update_student(
    id: int,
    updated_student: StudentInput,
    db: Session = Depends(get_db),
):
    student = db.get(StudentDB, id)
    if student is None:
        raise HTTPException(status_code=404, detail="Student not found")

    student.name = updated_student.name
    student.age = updated_student.age
    student.course = updated_student.course
    student.marks = updated_student.marks

    db.commit()
    db.refresh(student)
    return {
        "message": "Student updated successfully",
        "student": StudentOutput.model_validate(student),
    }


@app.delete("/students/{id}")
def delete_student(id: int, db: Session = Depends(get_db)):
    student = db.get(StudentDB, id)
    if student is None:
        raise HTTPException(status_code=404, detail="Student not found")

    db.delete(student)
    db.commit()
    return {"message": "Student deleted successfully"}