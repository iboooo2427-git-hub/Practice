from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from pydantic import BaseModel



app = FastAPI()

names = []


class NameItem(BaseModel):
    name: str


@app.get("/", response_class=HTMLResponse)
def read():
    all_names = ""
    
    for n in names:
        all_names += f"<li>{n}</li>\n"

    return f"""
            <h1>Saved names</h1>
            <ul>{all_names}</ul>
    """


@app.post("/items/")
def write(item: NameItem):
    names.append(item.name)
    return {"message": f"Created {item.name}"}


