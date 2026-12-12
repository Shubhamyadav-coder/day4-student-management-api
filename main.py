from fastapi import FastAPI, HTTPException, Response, status
from pydantic import BaseModel

#1. create the fastapi application 
app = FastAPI(
    title="student management api",
    description= "A crud api for managing students",
    version="1.0.0"

)

#2. define the model for creating/ replacing students 
class StudentCreate(BaseModel):
    name:str
    age: int
    course: str

#define the model for partial updates
class StudentUpdate(BaseModel):
    name:str | None = None
    age: int | None = None 
    course : str | None = None 

#4. temporary in-memory student storage 
students = {
    1: {
        "id": 1,
        "name": "rahul",
        "age": 20,
        "course": "Computer Engineering"
    },
    2: {
        "id": 2,
        "name": "priya",
        "age": 21,
        "course": "IT"
    }
}

#5. GET - retrieve all students 
@app.get("/students", tags=["Students"])
def get_students():
    return list(students.values())



@app.get("/students/search", tags=["Students"])
def search_students(course: str):
    results = []

    for student in students.values():
        if student["course"].lower() == course.lower():
            results.append(student)

    return results


@app.get("/students/filter", tags=["Students"])
def filter_students(course: str, min_age: int):

    results = []

    for student in students.values():
        if (
            student["course"].lower() == course.lower()
            and student["age"] >= min_age
        ):
            results.append(student)

    return results



#6. GET - Retrieve one students 
@app.get("/students/{student_id}", tags= [ "Students"])
def get_Student(student_id: int):

    if student_id not in students:
        raise HTTPException(
            status_code= status.HTTP_404_NOT_FOUND,
            detail= "Student not found"
        )

    return students[student_id]

#7. POST - create a student
@app.post(
    "/students",
    status_code= status.HTTP_201_CREATED,
    tags= ["Students"]

)
def create_student(student: StudentCreate):

    new_id = max(students.keys(), default=0) + 1

    new_student = {
        "id": new_id,
        **student.model_dump()
    }

    students[new_id] = new_student

    return new_student

# 8. PUT - Replace complete student information
@app.put("/students/{student_id}", tags=["Students"])
def replace_student(
    student_id: int,
    student: StudentCreate
):

    if student_id not in students:
        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )

    updated_student = {
        "id": student_id,
        **student.model_dump()
    }

    students[student_id] = updated_student

    return updated_student

# 9. PATCH - Update selected student fields
@app.patch("/students/{student_id}", tags=["Students"])
def update_student(
    student_id: int,
    student: StudentUpdate
):

    if student_id not in students:
        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )

    updates = student.model_dump(exclude_unset=True)

    students[student_id].update(updates)

    return students[student_id]

# 10. DELETE - Delete a student
@app.delete(
    "/students/{student_id}",
    status_code=status.HTTP_204_NO_CONTENT,
    tags=["Students"]
)
def delete_student(student_id: int):

    if student_id not in students:
        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )

    del students[student_id]

    return Response(
        status_code=status.HTTP_204_NO_CONTENT
    )

