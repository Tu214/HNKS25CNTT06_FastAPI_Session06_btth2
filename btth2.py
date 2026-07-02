from fastapi import FastAPI
from pydantic import BaseModel, Field
from typing import Optional

app = FastAPI()

class StudentCreateSchema(BaseModel):
    id: int
    code: str
    name: str = Field(..., min_length=1)
    email: str = Field(..., min_length=1)
    age: int = Field(..., gt=0)

class StudentUpdateSchema(BaseModel):
    code: str
    name: str = Field(..., min_length=1)
    email: str = Field(..., min_length=1)
    age: int = Field(..., gt=0)

student_list = [
    {"id": 1, "code": "SV001", "name": "Nguyen Van A", "email": "a@gmail.com", "age": 20},
    {"id": 2, "code": "SV002", "name": "Tran Thi B", "email": "b@gmail.com", "age": 22},
    {"id": 3, "code": "SV003", "name": "Le Van C", "email": "c@gmail.com", "age": 18}
]

@app.get('/students/filter')
def get_and_filter_students(
    keyword: Optional[str] = None,
    min_age: Optional[int] = None,
    max_age: Optional[int] = None
):
    filtered_result = student_list.copy()
    
    if keyword:
        lower_keyword = keyword.lower()
        filtered_result = [
            student for student in filtered_result
            if lower_keyword in student["name"].lower() 
            or lower_keyword in student["code"].lower() 
            or lower_keyword in student["email"].lower()
        ]
        
    if min_age is not None:
        filtered_result = [student for student in filtered_result if student["age"] >= min_age]
        
    if max_age is not None:
        filtered_result = [student for student in filtered_result if student["age"] <= max_age]
        
    return {
        "message": "Lay danh sach hoc vien thanh cong",
        "total": len(filtered_result),
        "data": filtered_result
    }

@app.get('/students')
def get_all_students():
    return {
        "message": "Lay toan bo danh sach hoc vien thanh cong",
        "total": len(student_list),
        "data": student_list
    }

@app.get('/students/{search_id}')
def get_student_detail(search_id: int):
    for student in student_list:
        if student["id"] == search_id:
            return {
                "message": f"Tim thay hoc vien co id {search_id}",
                "data": student
            }
    return {
        "message": "Student not found",
        "data": None
    }

@app.post('/students')
def create_new_student(input_data: StudentCreateSchema):
    for student in student_list:
        if student["id"] == input_data.id:
            return {
                "message": "ID da ton tai",
                "data": None
            }
            
    for student in student_list:
        if student["code"].lower() == input_data.code.lower():
            return {
                "message": "Code hoc vien da ton tai",
                "data": None
            }
            
    new_student = {
        "id": input_data.id,
        "code": input_data.code.upper(),
        "name": input_data.name,
        "email": input_data.email,
        "age": input_data.age
    }
    student_list.append(new_student)
    return {
        "message": "Them moi hoc vien thanh cong",
        "data": new_student
    }

@app.put('/students/{update_id}')
def update_existing_student(update_id: int, new_data: StudentUpdateSchema):
    target_student = None
    for student in student_list:
        if student["id"] == update_id:
            target_student = student
            break
            
    if target_student is None:
        return {
            "message": "Student not found",
            "data": None
        }
        
    for student in student_list:
        if student["code"].lower() == new_data.code.lower() and student["id"] != update_id:
            return {
                "message": "Code hoc vien da ton tai o hoc vien khac",
                "data": None
            }
            
    target_student["code"] = new_data.code.upper()
    target_student["name"] = new_data.name
    target_student["email"] = new_data.email
    target_student["age"] = new_data.age
    
    return {
        "message": f"Cap nhat thanh cong hoc vien co id {update_id}",
        "data": target_student
    }

@app.delete('/students/{delete_id}')
def delete_existing_student(delete_id: int):
    for student in student_list:
        if student["id"] == delete_id:
            student_list.remove(student)
            return {
                "message": f"Xoa thanh cong hoc vien co id {delete_id}",
                "data": student
            }
    return {
        "message": "Student not found",
        "data": None
    }