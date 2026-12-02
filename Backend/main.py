from contextlib import asynccontextmanager

from dotenv import load_dotenv
from fastapi import FastAPI

load_dotenv()

from database import init_indexes
from routers import chat_router, health_router


@asynccontextmanager
async def lifespan(app: FastAPI):
    await init_indexes()
    yield


app = FastAPI(title="Sentinel", lifespan=lifespan)

app.include_router(health_router.router)
app.include_router(chat_router.router)