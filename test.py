from fastapi import FastAPI
from pydantic import BaseModel
app = FastAPI()

@app.get("/siddhartha/borpu/xyz")
def add(a:int,b:int):
    return a+b

user_db = {1:{"name":"sudhansu","age":30},
           2:{"name":"siddhartha","age":25},
           3:{"name":"mustafa","age":34}}

class User(BaseModel):
    name:str
    age:int

@app.put("/user_db/data/v1/update/{user_id}")
def user_update(user_id:int,user:User):
    if user_id in user_db:
        user_db[user_id]=user.dict()
        return {"message":"user updated successfully","user":user_db[user_id]}
        print(user_id)
    else:
        return {"message":"user not found"}
    

@app.delete("/user_db/data/v1/delete/{user_id}")    
def delete_user(user_id:int):
    if user_id in user_db:
        del user_db[user_id]
        return {"message": "User deleted successfully"}
    else:
        return {"message": "User not found"}
