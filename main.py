# from fastapi import FastAPI,Request,Form
# from fastapi.templating import Jinja2Templates
# from fastapi.responses import RedirectResponse
# from pydantic import BaseModel,Field
# import sqlite3

# class Student(BaseModel):
#     name:str
#     age:int = Field (gt=18,le=30)
#     gender:str
#     marks:int = Field(gt=0,le=100)
#     course:str
#     image:str
#     status:int
    
# def get_connection():
#     connection=sqlite3.connect(
#         "student.db"
#     )
#     return connection

# templates= Jinja2Templates(
#     directory="templates"
# )

# get_connection()

# def create_table():
#     connection=get_connection()
#     cursor=connection.cursor()
#     q = """
#     CREATE TABLE IF NOT EXISTS students(
#     id INTEGER PRIMARY KEY AUTOINCREMENT,
#     name TEXT NOT NULL,
#     age INTEGER,
#     gender TEXT,
#     marks INTEGER,
#     course TEXT,
#     image TEXT,
#     status INTEGER
#     );
#     """
#     cursor.execute(q)
#     connection.commit()
#     connection.close()

# create_table()
# app=FastAPI()

# @app.get('/')
# def home(req:Request):
#     connection=get_connection()
#     cursor=connection.cursor()

#     q="select * from students"
#     cursor.execute(q)
#     students=cursor.fetchall()
#     print(students)
#     connection.close()
#     return templates.TemplateResponse(
#         request=req,
#         name="home.html",
#         context={"stds":students}
#     )

# @app.get('/students/add')
# def send_std_form(req:Request):
#     return templates.TemplateResponse(
#         request=req,
#         name="add-students.html",
#         context={}
#     )

# @app.post('/students/delete/{std_id}')
# def delete_std(req:Request,std_id:int):
#     connection=get_connection()
#     cursor=connection.cursor()
#     q="delete from students where id = ?"
#     cursor.execute(q,(std_id,))
#     connection.commit()
#     connection.close()
#     return RedirectResponse(url="/", status_code=303
# )

# @app.post('/student/add')
# def create_std(
#     name=Form(),
#     age=Form(),
#     gender=Form(),
#     marks=Form(),
#     course=Form(),
#     image=Form(),
#     status=Form()
#     ):

#     student=Student(
#         name=name,
#         age=age,
#         gender=gender,
#         marks=marks,
#         course=course,
#         image=image,
#         status=status
#     )

#     values= (student.name,student.age,student.gender,student.marks,student.course,student.image,student.status)
#     connection = get_connection()
#     cursor=connection.cursor()
#     q= """
#     INSERT INTO students(name,age,gender,marks,course,image,status)
#     values
#     (?,?,?,?,?,?,?)
#     """
#     cursor.execute(q, values)
#     connection.commit()
#     connection.close()
#     return RedirectResponse(url="/", status_code=303)

# @app.get('/students/{std_id}')
# def single_std(std_id:int ,req:Request):
#     connection=get_connection()
#     cursor= connection.cursor()
#     q="select * from students where id = ?"
#     cursor.execute(q,(std_id,))
#     student=cursor.fetchone()
#     print(student)
#     cursor.close()
#     return templates.TemplateResponse(
#         request=req,
#         name="single-std.html",
#         context={
#             "std":student
#         }
#     )
# @app.get('/students/edit/{std_id}')
# def edit_std(std_id:int,req:Request):
#     connection=get_connection()
#     cursor=connection.cursor()
#     q="select * from students where id = ?"
#     cursor.execute(q,(std_id,))
#     student=cursor.fetchone()
#     connection.close()
#     return templates.TemplateResponse(
#         request=req,
#         name="edit-std.html",
#         context={
#             "std":student
#         }
#     )

# @app.post("/students/edit/{std_id}")
# def update_std(req:Request,
#     std_id:int,
#     name=Form(),
#     age=Form(),
#     gender=Form(),
#     marks=Form(),
#     course=Form(),
#     image=Form(),
#     status=Form() ):

#     std_obj=Student(
#         name=name,
#         age=age,
#         gender=gender,
#         marks=marks,
#         course=course,
#         image=image,
#         status=status 
#     )

#     connection=get_connection()
#     cursor=connection.cursor()
#     q="""
#     UPDATE students
#     SET name=?,
#     age=?,
#     gender=?,
#     marks=?,
#     course=?,
#     image=?,
#     status=? where id =?
#     """
#     cursor.execute(q,(std_obj.name,std_obj.age,std_obj.gender,std_obj.marks,std_obj.course,std_obj.image,std_obj.status,std_id))
#     connection.commit()
#     connection.close()
#     return RedirectResponse(url="/", status_code=303)


from fastapi import FastAPI, Request, Form
from fastapi.templating import Jinja2Templates
from fastapi.responses import RedirectResponse
from pydantic import BaseModel, Field
import sqlite3


# FastAPI application
app = FastAPI()


# Student model
class Student(BaseModel):
    name: str
    age: int = Field(gt=18, le=30)
    gender: str
    marks: int = Field(gt=0, le=100)
    course: str
    image: str
    status: int


# Database connection
def get_connection():
    connection = sqlite3.connect("student.db")
    return connection


# Templates directory
templates = Jinja2Templates(
    directory="templates"
)


# Create database table
def create_table():
    connection = get_connection()
    cursor = connection.cursor()

    q = """
    CREATE TABLE IF NOT EXISTS students(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        age INTEGER,
        gender TEXT,
        marks INTEGER,
        course TEXT,
        image TEXT,
        status INTEGER
    );
    """

    cursor.execute(q)

    connection.commit()
    connection.close()


create_table()


# READ - Display all students
@app.get('/')
def home(req: Request):

    connection = get_connection()
    cursor = connection.cursor()

    q = "SELECT * FROM students"

    cursor.execute(q)

    students = cursor.fetchall()

    connection.close()

    return templates.TemplateResponse(
        request=req,
        name="home.html",
        context={
            "stds": students
        }
    )


# GET - Display add student form
@app.get('/students/add')
def send_std_form(req: Request):

    return templates.TemplateResponse(
        request=req,
        name="add-students.html",
        context={}
    )


# DELETE - Delete student
@app.post('/students/delete/{std_id}')
def delete_std(std_id: int):

    connection = get_connection()
    cursor = connection.cursor()

    q = "DELETE FROM students WHERE id = ?"

    cursor.execute(q, (std_id,))

    connection.commit()
    connection.close()

    return RedirectResponse(
        url="/",
        status_code=303
    )


# CREATE - Insert new student
@app.post('/student/add')
def create_std(
    name: str = Form(),
    age: int = Form(),
    gender: str = Form(),
    marks: int = Form(),
    course: str = Form(),
    image: str = Form(),
    status: int = Form()
):

    student = Student(
        name=name,
        age=age,
        gender=gender,
        marks=marks,
        course=course,
        image=image,
        status=status
    )

    values = (
        student.name,
        student.age,
        student.gender,
        student.marks,
        student.course,
        student.image,
        student.status
    )

    connection = get_connection()
    cursor = connection.cursor()

    q = """
    INSERT INTO students
    (name, age, gender, marks, course, image, status)
    VALUES (?, ?, ?, ?, ?, ?, ?)
    """

    cursor.execute(q, values)

    connection.commit()
    connection.close()

    return RedirectResponse(
        url="/",
        status_code=303
    )


# READ - Display single student
@app.get('/students/{std_id}')
def single_std(std_id: int, req: Request):

    connection = get_connection()
    cursor = connection.cursor()

    q = "SELECT * FROM students WHERE id = ?"

    cursor.execute(q, (std_id,))

    student = cursor.fetchone()

    connection.close()

    if student is None:
        return {"message": "Student not found"}

    return templates.TemplateResponse(
        request=req,
        name="single-std.html",
        context={
            "std": student
        }
    )


# GET - Display edit student form
@app.get('/students/edit/{std_id}')
def edit_std(std_id: int, req: Request):

    connection = get_connection()
    cursor = connection.cursor()

    q = "SELECT * FROM students WHERE id = ?"

    cursor.execute(q, (std_id,))

    student = cursor.fetchone()

    connection.close()

    if student is None:
        return {"message": "Student not found"}

    return templates.TemplateResponse(
        request=req,
        name="edit-std.html",
        context={
            "std": student
        }
    )


# UPDATE - Update student details
@app.post('/student/edit/{std_id}')
def update_std(
    std_id: int,
    name: str = Form(),
    age: int = Form(),
    gender: str = Form(),
    marks: int = Form(),
    course: str = Form(),
    image: str = Form(),
    status: int = Form()
):

    std_obj = Student(
        name=name,
        age=age,
        gender=gender,
        marks=marks,
        course=course,
        image=image,
        status=status
    )

    connection = get_connection()
    cursor = connection.cursor()

    q = """
    UPDATE students
    SET name = ?,
        age = ?,
        gender = ?,
        marks = ?,
        course = ?,
        image = ?,
        status = ?
    WHERE id = ?
    """

    values = (
        std_obj.name,
        std_obj.age,
        std_obj.gender,
        std_obj.marks,
        std_obj.course,
        std_obj.image,
        std_obj.status,
        std_id
    )

    cursor.execute(q, values)

    connection.commit()
    connection.close()

    return RedirectResponse(
        url="/",
        status_code=303
    )
