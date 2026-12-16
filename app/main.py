from fastapi import FastAPI

VERSION = "1.0.0"
app = FastAPI()

@app.get("/")
def root():
    return {"nom": "Awa Kane", "version": VERSION}
