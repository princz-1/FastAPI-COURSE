from fastapi import FastAPI, Path, Query, HTTPException
from pydantic import BaseModel, field_validator, computed_field, Field, EmailStr   
import json
app = FastAPI()

# Request Body using Post Method And getting data from user, It's written in URL 
# @app.post("/create-user")
# def create_user(name:str,age:int):
#     return  {
#     "Name":name,
#     "Age": age
# }



# Request Body using Post Method with dict And getting data from user, It's written in swaggerUI 
@app.post("/create-user")
def create_user(user:dict): # here we go with the dict it's not recommended bcoz it's unstructured and manually validate  
    return  {
    "message":"User Created",  #http://127.0.0.1:8000/create-user
    "data":user
}



'''
REQUEST BODY

POST -> data comes in the BODY (a JSON Object sent with the request)

When a function argument is a Pydantic Model, FastAPI reads it from the body and validates automatically, Bad Data -> 422

'''
# Helper Function 1
def load_data():
    with open('student.json','r') as file: 
        return json.load(file)
    
# Helper Function 1
def save_data(data):
    with open('student.json', 'w') as file:
        return json.dump(data, file, indent=4) # indent = 4 keeps the file readable

@app.get('/stud')
def get_stud():
    return load_data()


class Student(BaseModel):
    id      : str = Field(..., examples = ["S001"])
    name    : str = Field(..., min_length = 2, max_length = 50)
    age     : int = Field(..., gt = 0, le = 100)
    course  : str = Field(..., max_length = 50)
    marks   : int = Field(..., ge = 0, le = 100)
    email   : EmailStr


    # Custome Rule : Name must contain only letters and spaces
    @field_validator("name")
    @classmethod
    def check_name(cls, value):
        if not value.replace(" ", "").isalpha():
            raise valueError("Name must contain only letters and spaces")

        return value.title()
        
    @computed_field
    @property
    def grade(self) -> str :
            if self.marks >= 90:
                return "A+"
            elif self.marks >= 80:
                return "A"
            elif self.marks >= 70:
                return "B"
            elif self.marks >= 60:
                return "C"
            else: 
                return "Fail"


@app.post('/create', status_code = 201)
def create_student(student : Student):
    data = load_data()

    if student.id in data:
        raise HTTPException(
            status_code = 400,
            detail = f"Student with id '{student.id}' already exists!"
        )

    data[student.id] = student.model_dump(exclude={"id","grade"})
    save_data(data)

    return {
        "Message" : "Student Created Successful",
        "Student" : student
    }

class StudentUpdate(BaseModel):
    name    : str | None = Field(None, min_length = 2, max_length = 50)
    age     : int | None = Field(None, gt = 2 , lt = 100)
    course  : str | None = Field(None, max_length = 50)
    marks   : int | None = Field(None, gr = 0, le = 100)
    email   : EmailStr | None = None


@app.put("/update/{student_id}")
def update_student(
    student_update : StudentUpdate,
    student_id : str = Path(..., description="The Id of Student", examples = ["S001"])
):
    data = load_data()

    if student_id not in data:
        raise HTTPException(
            status_code = 404,
            detail = f"Student with '{student_id}' not Found!"
        )
    
    #STEP1 : The student as it is right now.
    existing = data[student_id] # data["S001"]

    #STEP2 : Only the fields the client actually sent
    update = student_update.model_dump()
    
    #STEP3 : COPY the new value on the top of old one.
    for key, value in update.items(): 
        existing[key] = value 

    #STEP4 : Check the final student again 
    student = Student(id=student_id, **existing)

    data[student_id] = student.model_dump(exclude = ["id", "grade"])
    save_data(data)

    return {
        "Message" : "Student updated Successfully",
        "Student" : student
    }


@app.delete("/delete/{student_id}")
def delete_student(
    student_id : str = Path(..., description = "The id of Student",
    examples = ["S001"])
):

    data = load_data()

    if student_id not in data:
        raise HTTPException(
            status_code = 404,
            detail = f"The student with id '{student_id}' Not Found!"
        )
    
    del data[student_id] # data[S001]
    save_data(data)

    return {
        "Message" : f"Student {student_id} delete successfull"
    }