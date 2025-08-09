from fastapi import FastAPI, Path
from typing import Optional
from pydantic import BaseModel

app= FastAPI()

#end point- one end of a communication channel/ where you send your request
#localhost/delete-user here delete-user is the end point
#eg: amazon.com/create-user
#The common http methods are:
#GET- GET AN INFORMATION
#POST- CREATE SOMETHING NEW
#PUT- UPDATE SOMETHING
#DELETE- DELETE SOMETHING

students={
    1: {
        "name": "john",
        "age": 17,
        "year":"year 12"
        }
}

class Student(BaseModel):
    name: str
    age: int
    year: str
#BaseModel is a class from pydantic that allows you to create a model for your data

class UpdateStudent(BaseModel):
    name: Optional[str] = None #Optional means that this field is not required
    age: Optional[int] = None
    year: Optional[str] = None

@app.get("/") #hoeme page
def index():
    return {"name": "First Data"}
#to run the server
#uvicorn fasthg:app --reload #uvicorn is a server to run the fastapi app 
#fasthg is the name of the file and app is the name of the FastAPI instance
#http://127.0.0.1:8000/docs to see documentation of all the api endpoints you have on your application  
#Path Parameters google.com/get-student/1 
#Path with Parameter: If you want to get a specific user, you wouldn't create a separate endpoint for every user 
#(e.g., /users/john, /users/mary). Instead, you use a path parameter: /users/{user_id}
@app.get("/get-student/{student_id}") #path parameter
def get_student(student_id: int  = Path(description="The ID of the student you want to retrieve", gt=0)):
    return students[student_id]
#Parameters in Path:
#description- A description of the parameter
#gt-greater than
#lt-less than
#ge-greater than or equal to
#le-less than or equal to

#Query Parameters
#query is to pass query into url
#google.com/results?search=Python here search=Python is the query parameter

@app.get('/get-by-name') #when you go to http://127.0.0.1:8000/get-by-name?name=john you'll get the result
def get_student(name: Optional[str]=None):
    for student_id in students:
        if students[student_id]["name"] == name:
            return students[student_id]
    return {"Data":"Not found"}
#Python does not allows you to first write an optional parameter and then a required parameter 
#so you have to write the required parameter first and then the optional parameter
#for example: def get_student(name: Optional[str]=None, type:int): will get an error
#or else you can write like this:
#def get_student(*, name: Optional[str]=None, type:int):

#Combining Path and Query Parameters
#You want to get 2 different values from the user, one from the path and one from the query

@app.get("/get-by-name/{student_id}") 
def get_student_by_name(*,student_id: int, name: Optional[str] = None, test: int): 
    #here student_id is the path parameter since it is there above and name and test are the query parameters
    #query parameters only inside the function
    for student_id in students:
        if students[student_id]["name"] == name:
            return students[student_id]
    return {"Data":"Not found"}

#Request Body and Post Method
#Information or data pass when creating anew object using POST method
#from pydantic import BaseModel
#we defined a class Student that inherits from BaseModel

@app.post("/create-student/{student_id}") #here {student_id} is the path parameter
def create_student(student_id: int, student: Student): #Student-class
    if student_id in students:
        return {"Error": "Student already exists"}
    students[student_id] = student
    return students[student_id]

#Put Method
#Not necessary to change all the information of an object
@app.put("/update-student/{student_id}")
def update_student(student_id: int, student: UpdateStudent):
    if student_id not in students:
        return {"Error": "Student not found"}
    #students[student_id] = student -not a good way to update the student since it will replace the whole object
    if student.name != None:
        students[student_id]['name'] = student.name
    if student.age != None:
        students[student_id]['age'] = student.age
    if student.year != None:
        students[student_id]['year'] = student.year
    return students[student_id]

#delete Method
@app.delete("/delete-student/{student_id}") #path parameter
def delete_student(student_id: int):
    if student_id not in students:
        return {"Error":"Student not found"}
    del students[student_id]
    return {"message": "Student deleted successfully"}
