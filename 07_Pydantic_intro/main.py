from fastapi import FastAPI
from pydantic  import BaseModel, Field, EmailStr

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

STEP 2 - FILED() RULES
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

STEP 4 - EMAILSTR
Checks the text really looks like an email.  

'''

class EmailStudent(BaseModel):
    name    : str
    email   : EmailStr

s = EmailStudent(name="prince", email="prince@gmail.com")
print(s.name)
print(s.email)




class User(BaseModel):
    name:str
    age:int



@app.post("/create-user")
def create_user(user:User): # Here instead of using dict go ahead with the Pydantic validation 
    return  {
    "message":"User Created",  #http://127.0.0.1:8000/create-user
    "data":user
}
