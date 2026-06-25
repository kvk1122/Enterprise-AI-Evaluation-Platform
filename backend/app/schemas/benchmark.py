from pydantic import BaseModel

class BenchmarkCreate(BaseModel):
    name: str
    description: str


class BenchmarkResponse(BaseModel):
    id: int
    name: str
    description: str

    class Config:
        from_attributes = True