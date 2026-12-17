from fastapi import FastAPI
from pydantic  import BaseModel, Field, EmailStr, field_validator, computed_field
import json


app = FastAPI()

# Pydantic is used to validate the data from given by the user and it's very structured formate to given the output and also it's handle the error that's the main thing for using pydantic 

'''
STEP 1  BASEMODEL + TYPE HINTS
we describe a student ONCE. Python check every student against it. 

'''
class simpleStudent(BaseModel): # Pydantic Model 
    name : str
    age : int 
    marks : int 


s = simpleStudent(name = 'Prince', age = "21", marks = 80)
print(s.name, s.age, s.marks)



'''

STEP 2 - FIELD() RULES
gt = Greater than           lt = less than 
ge = Greater or equal       le = less or equal

'''
class ruleStudent(BaseModel):
    name    : str = Field(..., min_length = 2, max_length = 50)     #... required
    age     : int = Field(..., gt = 0, lt = 100)                    # 1 to 99 
    marks   : int = Field(..., gt = 0, le = 100)                    # 0 to 100 
    course  : str = "Python"                                        # default value = Python
    phone   : str | None = None                                     # optional field can be empty 

s = ruleStudent(name = "Prince", age = 21, marks = 90)
print(s.name)
print(s.age)
print(s.marks)
print(s.course)
print(s.phone)


'''

STEP 3 - EMAILSTR
Checks the text really looks like an email.  

'''

class EmailStudent(BaseModel):
    name    : str
    email   : EmailStr

s = EmailStudent(name="prince", email="prince@gmail.com")
print(s.name)
print(s.email)




'''

STEP 4 - FINAL STUDENT MODEL 
1. field_validator   => Our OWN custom rule.
2. computed_field    => a value Pydantic calculates for Us. 

'''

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


s = Student(id = "S001",
            name = "Prince",
            age = 21,
            course = "Python",
            marks = 88,
            email = "prince@gmail.com"
            )

print(s.id)
print(s.name)
print(s.age)
print(s.course)
print(s.marks)
print(s.email)
print(s.grade)



'''

STEP 5 - MODEL_DUMP() 
turn a model back into Python dictionary (so that we can save it later)
It's convert object to dictionary 
'''
data = s.model_dump()
print(data)



'''

STEP 6 - CHECK OUR REAL DATA (students.json) 
Every student in our file will go through the Student Model 

'''

with open("student.json", "r") as file:
    raw = json.load(file)

for student_id, info in raw.items():
    s = Student(id = student_id, **info) # (**info) -> when we need to send the data to use **info it's unpack the dictionary to object 
    print(s.id, s.name, s.grade)












class User(BaseModel):
    name:str
    age:int



@app.post("/create-user")
def create_user(user:User): # Here instead of using dict go ahead with the Pydantic validation 
    return  {
    "message":"User Created",  #http://127.0.0.1:8000/create-user
    "data":user
}
