from pydantic import BaseModel


class ResultCreate(BaseModel):
    run_id: int
    testcase_id: int
    model_response: str