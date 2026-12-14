from sqlalchemy import create_engine, Column, Integer, String
from sqlalchemy.orm import sessionmaker, declarative_base, Session
from fastapi import FastAPI, Depends, HTTPException

app = FastAPI()

DATABAE_URL = "sqlite:///test.db"

engine = create_engine(DATABAE_URL, connect_args={"check_same_thread": False})

session_local = sessionmaker(bind=engine)

Base = declarative_base()

class Todos(Base):
    __tablename__ = "todos"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, index=True)
    completed = Column(String, default="False")

Base.metadata.create_all(bind=engine)


def get_db():
    db = session_local()
    try:
        yield db
    finally:
        db.close()

# create API
@app.post("/todos")
def create_todo(title: str, db: Session = Depends(get_db)):
    todo = Todos(title=title)
    db.add(todo)
    db.commit()
    db.refresh(todo)
    return {
        "message":"todo created successfully",
        "data": todo
    }

# Read All data
@app.get("/todos")
def read_todos(db: Session = Depends(get_db)):
    todos = db.query(Todos).all()

    return {
        "message":"fetched successfully",
        "total": len(todos),
        "data":todos
    }


# Read data by id
@app.get("/todos/{id}")
def read_todo(id:int, db:Session = Depends(get_db)):
    todo = db.query(Todos).filter(Todos.id == id).first()
    if not todo:
        raise HTTPException(
            status_code = 404,
            detail = "Todo not found"
        )
    return todo


# update data
@app.put("/todos/{id}")
def update_todo(id:int, title:str, db:Session = Depends(get_db)):
    todo = db.query(Todos).filter(Todos.id == id).first()
    if not todo:
        raise HTTPException(
            status_code = 404,
            detail = "Todo not found"
        )
    todo.title = title
    db.commit()
    db.refresh(todo)


    return {
        "message":"Updated successfully",
        "data":todo
    }


# Delete API
@app.delete("/todos/{id}")
def delete_todo(id:int, db:Session = Depends(get_db)):
    todo = db.query(Todos).filter(Todos.id == id).first()
    if not todo:
        raise HTTPException(
            status_code = 404,
            detail = "Todo not found"
        )
    
    db.delete(todo)
    db.commit()

    return{
        "message": "Todo deleted",
        "data":todo
    }