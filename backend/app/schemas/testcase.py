from pydantic import BaseModel


class TestCaseCreate(BaseModel):
    question: str
    expected_answer: str


class TestCaseResponse(BaseModel):
    id: int
    benchmark_id: int
    question: str
    expected_answer: str

    class Config:
        from_attributes = True