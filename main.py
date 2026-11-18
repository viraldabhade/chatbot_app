from fastapi import FastAPI
from gemini import generate_reply


app = FastAPI()

@app.get("/")
def read_root():
    return {"message": "Hello, World!"}


@app.get("/home")
def chat():
    response = generate_reply([{"role": "user", "content": "Hello, who are you?"}])
    return {"response": response}
