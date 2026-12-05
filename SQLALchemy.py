"""
================= SQLALCHEMY DATABASE NOTES =================

1. create_engine()
Creates the database engine to manage communication with the database.
DATABASE_URL specifies the database type and location.

2. connect_args
check_same_thread=False allows SQLite connections to be used
across different threads (useful with FastAPI).

3. sessionmaker()
Creates a Session factory.
Each time session_local() is called, a new database Session is created.
bind=engine connects these sessions to our database engine.

4. declarative_base()
Creates a Base class that all SQLAlchemy ORM models inherit from.
ORM models represent database tables as Python classes.

5. Model (Todo)
__tablename__ defines the actual database table name.
Column() defines table columns and their data types.
primary_key=True uniquely identifies each record.
index=True creates an index to improve search performance.

6. Base.metadata.create_all()
Creates all registered model tables in the database if they don't exist.
Does not automatically update existing table structures.

7. get_db() - Database Dependency
session_local() creates a new database session.
yield db provides that session to the API endpoint.
finally executes cleanup code after the request.
db.close() closes the session and releases its resources.

8. Depends(get_db)
FastAPI Dependency Injection.
Automatically executes get_db() and injects its yielded
database session into the endpoint's db parameter.

9. db.query(Todo).all()
Fetches all records from the Todo table.
Equivalent SQL: SELECT * FROM todos;

=============================================================="""


from sqlalchemy import create_engine, Column, Integer, String
from sqlalchemy.orm import sessionmaker, declarative_base, Session
from fastapi import FastAPI, Depends

app = FastAPI()

DATABASE_URL = "sqlite:///test.db"
engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False})

session_local = sessionmaker(bind=engine)

Base = declarative_base()

class Todo(Base):
    __tablename__ = "todos"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, index=True)
    completed = Column(String)

Base.metadata.create_all(bind=engine)


def get_db():
    db = session_local()
    try:
        yield db
    finally:
        db.close()


@app.get("/todos")
def read_todos(db: Session = Depends(get_db)):
    return {
        "message": "Database connected successfully",
    }