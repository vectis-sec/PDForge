from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Welcome to PDFForge"}

@app.get('/about')
def about():
    return {'message': 'PDForge is a platform where you can do anything with a PDF'}
