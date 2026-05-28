from fastapi import FastAPI

app = FastAPI()

@app.get("/")
async def root():
    return {"message": "Hello, world!"}

@app.get("/name")
async def get_name():
    return {"name": "Mudasir Ahmed"}
