from fastapi import FastAPI


app = FastAPI()

@app.get('/')
def index():
   return "heyy world, Mohamed Gouda comming soon"

@app.get('/json')
def json():
    return {'data':{'name':'Mohamed Gouda'}}

@app.get('/about')
def about():
    return {'data':'About Page'}