from fastapi import FastAPI

app = FastAPI(title='Products Service')

@app.get('/')
def root():
    return {'message': 'Products Service Running 🚀'}