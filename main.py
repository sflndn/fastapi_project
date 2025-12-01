from fastapi import FastAPI
from fastapi.responses import RedirectResponse
from database.connection import init_mongodb
from routes.users import user_router
from routes.events import event_router
import uvicorn

app = FastAPI()

app.include_router(user_router, prefix="/user")
app.include_router(event_router, prefix="/event")

@app.on_event("startup")
async def on_startup():
    await init_mongodb()
    print("MongoDB initialized successfully")

@app.get("/")
async def home():
    return RedirectResponse(url="/event/")

if __name__ == '__main__':
    uvicorn.run("main:app", host="0.0.0.0", port=8080, reload=True)