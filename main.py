from fastapi import FastAPI
from app.routes import notes

app = FastAPI(
    title="Notes API",
    description="A simple API to create, read, update, and delete notes.",
    version="1.0.0"
)

# Include notes router
app.include_router(notes.router)

# Root endpoint
@app.get("/")
def read_root():
    return {"message": "Welcome to the Notes API!"}
