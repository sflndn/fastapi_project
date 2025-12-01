from beanie import Document
from pydantic import BaseModel, ConfigDict, EmailStr
from typing import List, Optional


class User(Document):
    email: EmailStr
    password: str
    events: List[str] = []

    model_config = ConfigDict(
        json_schema_extra={
            "example": {
                "email": "fastapi@packt.com",
                "password": "strong!!!",
                "events": []
            }
        }
    )

    class Settings:
        name = "users"


class UserSignIn(BaseModel):
    email: EmailStr
    password: str