from pydantic import BaseModel


class output_schema(BaseModel):
    id: int
    title: str
    content: str