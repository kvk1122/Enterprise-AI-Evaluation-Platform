from fastapi import APIRouter
from fastapi import Depends

from sqlalchemy.orm import Session

from app.db.session import get_db
from app.models.run import Run
from app.schemas.run import RunCreate
from app.models.result import Result
from app.models.testcase import TestCase
from app.models.run import Run
from app.models.result import Result
from app.models.testcase import TestCase

from app.services.model_service import (
    generate_response
)

from app.services.scoring_service import (
    similarity_score
)

router = APIRouter() 
@router.post("/{run_id}/execute")
def execute_run(
    run_id: int,
    db: Session = Depends(get_db)
):

    run = db.query(Run).filter(
        Run.id == run_id
    ).first()

    if run is None:
        return {
            "error": "Run not found"
        }

    testcases = db.query(TestCase).filter(
        TestCase.benchmark_id == run.benchmark_id
    ).all()

    for testcase in testcases:

        response = generate_response(
                model_name=run.model_name,
                question=testcase.question
        )

        score = similarity_score(
            testcase.expected_answer,
            response
        )

        db_result = Result(
            run_id=run.id,
            testcase_id=testcase.id,
            model_response=response,
            score=score
        )

        db.add(db_result)

    db.commit()

    return {
        "message": "run executed",
        "questions_processed": len(testcases)
    }
@router.get("/{run_id}/results")
def get_run_results(
    run_id: int,
    db: Session = Depends(get_db)
):

    results = db.query(Result).filter(
        Result.run_id == run_id
    ).all()

    output = []

    for result in results:

        testcase = db.query(TestCase).filter(
            TestCase.id == result.testcase_id
        ).first()

        output.append(
            {
                "question": testcase.question,
                "expected_answer": testcase.expected_answer,
                "model_response": result.model_response,
                "score": result.score
            }
        )

    return output
@router.post("/{benchmark_id}")
def create_run(
    benchmark_id: int,
    run: RunCreate,
    db: Session = Depends(get_db)
):
    db_run = Run(
        benchmark_id=benchmark_id,
        model_name=run.model_name
    )

    db.add(db_run)
    db.commit()
    db.refresh(db_run)

    return db_run