from typing import Annotated
from fastapi import FastAPI, Form
from fastapi.responses import HTMLResponse
from pydantic import BaseModel

app = FastAPI()


class NameItem(BaseModel):
    name: str
    age: int


people = {}


@app.get("/", response_class=HTMLResponse)
def read():
    text = ""
    
    for name, age in people.items():
        text += f"\n<li>{name} is {age} years old</li>"


    return f"""
            <h1>Saved names</h1>
            <form action="/" method="post">
                <input name="name" placeholder="Enter a name: " required>
                <input type="number" name="age" placeholder="Enter an age: " required>
                <button>Add</button>
            </form>
            <ul>{text}</ul>
    """

@app.post("/", response_class=HTMLResponse)
def write(item: Annotated[NameItem, Form()]):
    people[item.name] = item.age
    return read()


