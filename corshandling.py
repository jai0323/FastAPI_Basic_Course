from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

# Allowed Origins
origins =[
    "http://localhost",
]


app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],  #GET, POST, PUT, DELETE 
    allow_headers=["*"]
)

@app.get("/home")
def home():
    return {
        "message":"CORS Enabled"
    }

@app.post("/")
def index():
    return {
        "message":"CORS Enabled"
    }