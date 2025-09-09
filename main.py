from fastapi import FastAPI

app = FastAPI(title="E-Library API")

@app.get("/")
def root():
    return {"message": "API працює"}

@app.get("/books")
def list_books():
    return [{"id": 1, "title": "Приклад книги"}]
