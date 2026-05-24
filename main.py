import os
from fastapi import FastAPI
app=FastAPI()
@app.get('/')
def root(): return {'fastapi':True,'env':os.environ.get('VARITY_TEST_ENV','unset')}
@app.get('/env')
def env(): return 'ENV='+os.environ.get('VARITY_TEST_ENV','unset')
