from fastapi import FastAPI
from fastapi_pagination import add_pagination

from .app.api import routers as api_routers

app = FastAPI()
[app.include_router(router, prefix="/v1") for router in api_routers]
add_pagination(app)


@app.on_event("startup")
async def startup_event(): ...


@app.on_event("shutdown")
async def shutdown_event(): ...
