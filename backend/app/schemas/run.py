from pydantic import BaseModel


class RunCreate(BaseModel):
    model_name: str


class RunResponse(BaseModel):
    id: int
    benchmark_id: int
    model_name: str
    status: str

    class Config:
        from_attributes = True