from fastapi import FastAPI, HTTPException, Request, Depends,Header
from pydantic import BaseModel
from fastapi.responses import JSONResponse

app = FastAPI()

def get_token_header(token: str =Header(None)):
    if token != "mysecrettoken":
        raise HTTPException(
            status_code=400, 
            detail="Unauthorized"
        )
    return {
        "user":"Authenticated User"
    }

@app.get("/secure")
def secure_data(user = Depends(get_token_header)):
    return {
        "message" : "Secure Data Accessed",
        "user": user
    }



def common_logic():
    return{
       "message":"common logic executed" 
    }

@app.get("/home")
def home(data = Depends(common_logic)):
    return data


def get_current_user(status:bool):
    if status:
        return {
            "user_name":"Jai Shobhit",
            "age" : 26,
            "gender":"male"
        }
    raise HTTPException (
        status_code=403,
        detail={
            "status":"error",
            "message":"Access Denied"
        }
    )

@app.get("/profile")
def profile(user= Depends(get_current_user)):
    return user

@app.get("/dashboard/{status}")
def dashboard(status:bool,user= Depends(get_current_user)):
    return user