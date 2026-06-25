from fastapi import APIRouter
from fastapi import Depends

from sqlalchemy.orm import Session

from app.db.session import get_db
from app.schemas.result import ResultCreate
from app.models.result import Result
from app.models.testcase import TestCase
from app.services.scoring_service import similarity_score

router = APIRouter()


@router.post("/")
def create_result(
    result: ResultCreate,
    db: Session = Depends(get_db)
):

    testcase = db.query(TestCase).filter(
        TestCase.id == result.testcase_id
    ).first()

    score = similarity_score(
        testcase.expected_answer,
        result.model_response
    )

    db_result = Result(
        run_id=result.run_id,
        testcase_id=result.testcase_id,
        model_response=result.model_response,
        score=score
    )

    db.add(db_result)
    db.commit()
    db.refresh(db_result)

    return db_result