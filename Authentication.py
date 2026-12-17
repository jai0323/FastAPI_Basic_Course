from fastapi import FastAPI,HTTPException,Depends,Header
from jose import jwt
from datetime import datetime, timedelta,timezone

app = FastAPI()

SECRET_KEY="MYSECRET"
ALGO = "HS256"

def create_token(data:dict):
    to_encode = data.copy()
    expire = datetime.now(timezone.utc) + timedelta(minutes=30)
    to_encode.update({
        "exp":expire
    })

    token = jwt.encode(to_encode, SECRET_KEY, ALGO)

    return token

# Login API (Token generate)
@app.post("/login")
def login(username:str, password:str):
    if username != "jai45" or password != "1234":
        raise HTTPException(
            status_code=401,
            detail="Invalid Credentials"
        )
    token = create_token({"username":username})

    return { "access_token" : token}


# Token Verification
def verify_token(token:str =Header(None)):
    try:
        payload = jwt.decode(token, SECRET_KEY, ALGO)
        return payload
    except:
        raise HTTPException(
            status_code=401,
            detail="Token expired/invalid"
        )

# protected route
@app.get("/secure")
def secure_data(user = Depends(verify_token)):
    return{
        "message":"Secure Data Accessed",
        "user":user
    }