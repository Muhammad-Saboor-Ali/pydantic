from pydantic import BaseModel,field_validator,EmailStr
from fastapi import FastAPI
app = FastAPI()
class checking(BaseModel):
    email:str

    @field_validator('email',mode='after')
    @classmethod
    def email_checking(cls,value):
        if "@" not in value:
            raise ValueError("Not an email!")
        return value
user = checking(email='saboor536')
print(user)