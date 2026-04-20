from fastapi import FastAPI
app =  FastAPI()
from pydantic import BaseModel

@app.get("/")
def greet():
    return "Hello Welcome to my Website "

# @app.get ("/user/{name},{age}")
# def user_id (name:str,age:int):
#     if name == str:
#         return "welcome back "+name
#     if age == int:
#         return "your age is  "+age
#     else:
#         return "invalid input "
@app.get("/login")
def login (username:str,password:str):
    if username == "Admin" and password == "123":
        return {"Status":"Success"}
    else:
        return {"Status":"failure"}




class User_Model(BaseModel):
    
        first_name :str
        Last_name : str
        age:int
        address : str
        phone : str


@app.post("/sign_up")
def sign_in (user:User_Model):
     return user.first_name



