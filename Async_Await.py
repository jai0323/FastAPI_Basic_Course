import time 
import asyncio
from fastapi import FastAPI

app = FastAPI()


def task():
    time.sleep(3)
    return "Task completed"

@app.get("/")
async def task1():
    await asyncio.sleep(3)
    return{ "message":"Task1 completed"

    }
