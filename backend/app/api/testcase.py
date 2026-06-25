from fastapi import APIRouter
from fastapi import Depends

from sqlalchemy.orm import Session

from app.db.session import get_db
from app.models.testcase import TestCase
from app.schemas.testcase import TestCaseCreate

router = APIRouter()


@router.post("/{benchmark_id}")
def create_test_case(
    benchmark_id: int,
    testcase: TestCaseCreate,
    db: Session = Depends(get_db)
):
    db_testcase = TestCase(
        benchmark_id=benchmark_id,
        question=testcase.question,
        expected_answer=testcase.expected_answer
    )

    db.add(db_testcase)
    db.commit()
    db.refresh(db_testcase)

    return db_testcase


@router.get("/{benchmark_id}")
def get_test_cases(
    benchmark_id: int,
    db: Session = Depends(get_db)
):
    return db.query(TestCase).filter(
        TestCase.benchmark_id == benchmark_id
    ).all()