from pydantic import BaseModel, EmailStr, field_validator

class ParticipantCreate(BaseModel):
    name: str
    email: EmailStr
    event: str
    age: int

    @field_validator("name")
    def validate_name(cls, value):
        if any(char.isdigit() for char in value):
            raise ValueError("Name must not contain digits")
        return value

    @field_validator("age")
    def validate_age(cls, value):
        if value < 12 or value > 120:
            raise ValueError("Age must be between 12 and 120")
        return value