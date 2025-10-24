from fastapi import FastAPI

app = FastAPI(title='Payments Service')

@app.get('/')
def root():
    return {'message': 'Payments Service Running 🚀'}