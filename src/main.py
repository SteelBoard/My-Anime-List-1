from fastapi import FastAPI
import src.models
from src.core import Base, sync_engine
from src.routers import routers_user


app = FastAPI()

Base.metadata.drop_all(sync_engine)
Base.metadata.create_all(sync_engine)

app.include_router(routers_user)