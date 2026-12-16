from fastapi import FastAPI
app=FastAPI(title='shh-agent')
@app.get('/api/health')
def h(): return {'status':'ok','node':'shh-agent'}
