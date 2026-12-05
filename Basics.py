from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

# Home route
@app.get("/")
def home():
    return {"message": "Welcome to the FastAPI application!"}

# About Route 
@app.get("/about")
def about():
    return {"message":"This is about page"}


#Dynamic routes
@app.get("/users/{user_id}")
def get_user(user_id):
    return {"user_id": user_id}

#Dynamic routes with data types
@app.get("/user/{user_id}")
def get_user_by_id(user_id: int):
    return {"user_id": user_id}


# Query Parameters
@app.get("/items")
def get_items(name):
    return {"name": name}

# Query Parameters optional
@app.get("/products")
def get_products(name: str = None):
    return {"name": name}

# Post Request
@app.post("/login")
def login(user : dict):
    return {
        "user": user
    }

# Post Request with Pydantic Model
class User (BaseModel):
    name:str
    age:int

@app.post("/create_user")
def create_user(user: User):
    return {
        "message": "User created successfully",
        "user": user
    }



# nested models in pydantic
class Address(BaseModel):
    street: str
    city: str
    state: str
    zip_code: str

class UserNested(BaseModel):
    name: str
    age: int
    address: Address

@app.post("/create_nested_user")
def create_nested_user(user: UserNested):
    return {
        "messeage":"User Created!",
        "data": user 
    }


    

#Response Model
# used to remove sensitive data from response
class UserR(BaseModel):
    name: str
    age: int
    password: str

class UserResponse(BaseModel):
    name: str
    age: int

@app.get("/user_response", response_model = UserResponse)
def get_user_response():
    return{
        "name":"Jai",
        "age":21,
        "password":"12345"  # this will not go in response becoz of response model
    }




#Status code and Response 
from fastapi import status

@app.post("/create_user_status", status_code = status.HTTP_201_CREATED)
def create_user_status():
    return{
        "message":"User Created!"
    }



#Basic Error Handling , HTTP Exception, global exception

from fastapi import HTTPException

@app.get("/get_user_BEH/{user_id}")
def get_user_BEH(user_id:int):
    if user_id == 1:
        raise HTTPException(
            status_code=404,
            detail="user id 1 is invalid"
        )
    return {
        "name": " Jai Shobhit"
    }

#Custom Error 
from fastapi import HTTPException, Request
from fastapi.responses import JSONResponse
class UserNotFoundException(Exception):
    def __init__(self, name:str):
       self.name = name


# global error handler
@app.exception_handler(UserNotFoundException)
def UserNotFound_Exc( request : Request, exc : UserNotFoundException):
    return JSONResponse(
        status_code=404,
        content={
            "status":"Error",
            "message":f"User {exc.name} not found"
        }
    )
@app.get("/user_CE/{name}")
def get_username_CE(name:str):
    if name !="Jai":
        raise UserNotFoundException(name)
    return {
        "name":name
    }
