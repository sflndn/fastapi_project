from fastapi import FastAPI
from todo import todo_router
app = FastAPI()

@app.get("/")
async def welcome() -> dict:
	return {"message": "Sayfulina Diana"}

app.include_router(todo_router)