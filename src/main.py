from fastapi import FastAPI
from contextlib import asynccontextmanager
from pymongo import AsyncMongoClient
from beanie import init_beanie

from config.environment import MONGO_URI

from models.user import User

from routes.user import router as users_router

@asynccontextmanager
async def lifespan(app: FastAPI):
    client = AsyncMongoClient(MONGO_URI)
    app.state.mongo_client = client
    await init_beanie(
        database=client.get_default_database(),
        document_models=[
            User
        ],
    )
    print("Database connected and Beanie initialized!")
    yield

    await client.close()
    print("Database connection closed!")


app = FastAPI(lifespan=lifespan)

app.include_router(users_router)