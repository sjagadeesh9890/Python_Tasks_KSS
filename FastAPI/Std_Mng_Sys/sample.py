from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()


# while adding or updating a student  giving details
class StudentInput(BaseModel):
    name: str
    age: int
    course: str
    marks: int


# To store student records temporarly in a list
students = []
next_student_id = 1


# Q1. checking the server running or not
@app.get("/")
def home():
    return {"message": "Student Management API is running"}


# Q2. Adding new student
@app.post("/students", status_code=201)
def add_student(student: StudentInput):
    global next_student_id

    new_student = {
        "id": next_student_id,
        **student.model_dump()
    }

    students.append(new_student)
    next_student_id += 1

    return {"message": "Student added successfully"}


# Q3. fetching all students records
@app.get("/students")
def get_all_students():
    return students


# Q4. fetching student record by their ID
@app.get("/students/{id}")
def get_student(id: int):
    for student in students:
        if student["id"] == id:
            return student

    raise HTTPException(status_code=404, detail="Student not found")


# Q5. update student details with ID
@app.put("/students/{id}")
def update_student(id: int, updated_student: StudentInput):
    for student in students:
        if student["id"] == id:
            student.update(updated_student.model_dump())
            return {
                "message": "Student updated successfully",
                "student": student
            }

    raise HTTPException(status_code=404, detail="Student not found")


# Q6. Delete student record with ID
@app.delete("/students/{id}")
def delete_student(id: int):
    for index, student in enumerate(students):
        if student["id"] == id:
            students.pop(index)
            return {"message": "Student deleted successfully"}

    raise HTTPException(status_code=404, detail="Student not found")