from fastapi import FastAPI
from source.routs import base
from source.routs import data
app=FastAPI()
app.include_router(base.baserouter)
app.include_router(data.data_router)
