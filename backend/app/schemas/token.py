from pydantic import BaseModel, EmailStr

class Token(BaseModel):
    access_token: str
    token_type: str
    doctor_name: str | None = None

class TokenPayload(BaseModel):
    sub: int = None

class Login(BaseModel):
    email: EmailStr
    password: str
