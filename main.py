from fastapi import FastAPI
from fastapi.responses import HTMLResponse


app = FastAPI()

@app.get("/", response_class=HTMLResponse)
def read_root():
    return """
        <h1>Hello world</h1>
        <h2>My name is Ibrohim</h2>
    """
