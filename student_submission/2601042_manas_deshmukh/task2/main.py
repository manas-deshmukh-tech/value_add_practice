import mysql.connector
from fastapi import FastAPI
from pydantic import BaseModel, EmailStr

app = FastAPI()

connection = mysql.connector.connect(
    host="localhost",
    user="root",
    password="mD93223304",
    database="college_db",
)


@app.get("/health")
def health():
    return {
        "message": "Server is running"
    }


class StudentCreate(BaseModel):
    name: str
    email: EmailStr
    course: str


@app.post("/students", status_code=201)
def create_student(student: StudentCreate):
    cursor = connection.cursor()
    try:
        query = """
        INSERT INTO students (name, email, course)
        VALUES (%s, %s, %s)
        """
        values = (student.name, student.email, student.course)

        cursor.execute(query, values)
        connection.commit()
        student_id = cursor.lastrowid
    finally:
        cursor.close()

    return {
        "message": "Student created successfully",
        "id": student_id
    }