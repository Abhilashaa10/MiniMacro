from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

from macro import run_macro

app = FastAPI()

#uvicorn main:app --reload

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class ProgramInput(BaseModel):
    code: str

@app.get("/")
def home():

    return {
        "message": "MiniMacro Backend Running"
    }

@app.post("/process")
def process(program: ProgramInput):

    result = run_macro(program.code)

    return result