from fastapi import FastAPI, HTTPException, Path, Query
import json
from pathlib import Path as FilePath

app = FastAPI()

# Query Parameter with the using this URL (users/name=prince)
# @app.get("/users")
# def get_users(name):
#     return{
#         "Name":name
#     }

# Query Parameter with the using this URL (users/name=prince) but this way we are getting error if we don't assign any value so in this way to using (name:str = None)  
@app.get("/users")
def get_users(name:str = None):
    return{
        "Name":name
    }



# Query Parameter with the using Default parameters  
@app.get("/products")
def get_products(limit:int = 10):
    return{
        "Limit":limit
    }


# Query Parameter with the using Multiple parameters  
@app.get("/items")
def get_items(name:str = None,price:int = 10):
    return{
        "ItemsName":name,
        "Price": price
    }







def stud():
    student_file = FilePath(__file__).with_name("student.json")
    with student_file.open("r", encoding="utf-8") as file:
        return json.load(file)
    
@app.get('/stud')
def get_stud():
    return stud()


@app.get('/stud/{student_id}')
def get_id(
    student_id : str = Path(...,
    description="This is student Id",
    examples=["S001"])
    ):
    data = stud()

    if student_id not in data:
        raise HTTPException(
            status_code = 404,
            detail = f"Student With Id {student_id} Does't exist."
        )
    return data[student_id]


@app.get('/filter')
def filter_student(course : str = Query(None,
description="Show Only Student in this course",
examples=["Python"])
):

    data = stud()

    if course is None:
        return data

    filtered = {}
    for student_id, info in data.items():
        if info['course'].lower() == course.lower():
            filtered[student_id] = info
    
    return filtered 

SORT_FIELDS = ['marks', 'age', 'name']
SORT_ORDER = ["asc", "desc"]

@app.get('/sort')
def sort_students(
    sort_by : str = Query("marks", description="Sort by marks, name, age", examples=["marks"]),

    order : str = Query("asc", description="asc and desc", examples=["asc,desc"])
):
    # If the Given  sort by given input does't belongs to (marks, age, name) we will raise on error. 
    if sort_by not in SORT_FIELDS:
        raise HTTPException(
            status_code = 404,
            detail = f"Invalid sort_by {sort_by}, Choose by given {SORT_FIELDS}"
        )
    # If the Given order by given input does't belongs to any (asc, desc) we will raise on error.
    if order not in SORT_ORDER:
        raise HTTPException(
            status_code = 404,
            detail = f"Invalid Order_by {order}, Choose By given {SORT_ORDER}"
        )
    data = stud()

    #Step-1 Trun the dictionary into a list, putting the id inside each student 
    student = []
    
    for student_id , info in data.items():
        info["id"] = student_id
        student.append(info)

    #Step-2 Sort the list by the choosen field
    reverse = (order=='desc')
    sorted_students = sorted(student, key=lambda s: s[sort_by], reverse=reverse)

    return sorted_students 


'''
PAGINATION
http://127.0.0.1:8000/paginate?page=1&limit=2

page -> Which page you want 
limit -> how many students(records) on one page

Formula:
start = page 1 * limit
end =   start + limit 
'''


@app.get("/paginate")
def paginate_student(

    page:int = Query(1,ge=1,description="Which page you want(start from 1)"),

    limit:int = Query(2, ge=1, le=100, description= "How Many students on one page (1 to 100) ")):

    data = stud()

    # Turn the dictionary into a list, putting the ID inside each student 
    student = []
    for student_id, info in data.items():
        info['id'] = student_id
        student.append(info)
    
    start = (page-1) * limit
    end = start + limit 

    page_student = student[start : end]

    total_student = len(student)

    return {
        "page" : page,
        "limit" : limit,
        "total_students" : total_student,
        "students" : page_student 
    }


