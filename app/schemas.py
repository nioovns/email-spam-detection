from pydantic import BaseModel, Field


class EmailRequest(BaseModel):
    text: str = Field(
        ...,
        min_length=1,
        description="Email subject and body"
    )