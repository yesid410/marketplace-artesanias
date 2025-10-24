from fastapi import FastAPI

app = FastAPI(title='Orders Service')

@app.get('/')
def root():
    return {'message': 'Orders Service Running 🚀'}