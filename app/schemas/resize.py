from pydantic import BaseModel


class ResizeArguments(BaseModel):
    width: int
    height: int


class ResizeMetadata(BaseModel):
    original_filename: str
    format: str
    width: int
    height: int
