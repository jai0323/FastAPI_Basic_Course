from fastapi import FastAPI, HTTPException, Depends
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
from datetime import datetime, timedelta, timezone
from jose import jwt
from passlib.context import CryptContext

app = FastAPI()

# JWT CONFIG
JWT_SECRET_KEY = "MYSECRECT"
ALGORITHUM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 30

# PASSWORD HASHING
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

# OAUTH2 SETUP
oauth2_schema = OAuth2PasswordBearer(tokenUrl = "/login")

# Dummy user data
fake_user_db = {
    "admin": {
        "username": "admin",
        "full_name": "Admin User",
        "email": "admin@example.com",
        "hashed_password": pwd_context.hash("jai123")
    }
}

# Hash password 
def hash_password(password: str):
    return pwd_context.hash(password)

# Verify password 
def verify_password(plain_password: str, hashedpassword:str):
 return pwd_context.verify(plain_password, hashedpassword)

# Create Access Token
def create_access_token(data:dict):
   to_encode = data.copy()
   expire = datetime.now(timezone.utc) + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
   to_encode.update({"exp": expire})
   token = jwt.encode(to_encode, JWT_SECRET_KEY, algorithm=ALGORITHUM)
   return token

# Verify Access Token
def verify_access_token(token:str = Depends(oauth2_schema)):
    try:
       payload = jwt.decode(token, JWT_SECRET_KEY, algorithms=[ALGORITHUM])
       return payload 
    except:
       raise HTTPException(
          status_code=401,
          detail = " Token expired or invalid"
       )

# login API (OAuth2)
@app.post("/login")
def login(formdata: OAuth2PasswordRequestForm = Depends()):
    user = fake_user_db.get(formdata.username)
    if not user or not verify_password(formdata.password, user["hashed_password"]):
       raise HTTPException(
          status_code = 401,
          detail = "Invalid username or password"
       )
    access_token = create_access_token(data={"username":formdata.username})
    return {"access_token": access_token, "token_type": "bearer"}


# Secured Route
@app.get("/secure")
def secure_route(user = Depends(verify_access_token)):
    return {
        "message": "Secure Data Accessed",
        "user": user
    }
