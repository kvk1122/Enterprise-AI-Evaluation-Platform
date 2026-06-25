from fastapi import APIRouter
from fastapi import Depends
from sqlalchemy.orm import Session
from app.models.result import Result
from app.models.run import Run
from app.models.testcase import TestCase
from app.models.benchmark import Benchmark
from app.db.session import get_db
from app.models.benchmark import Benchmark
from app.schemas.benchmark import BenchmarkCreate

router = APIRouter()


@router.get("/")
def health():
    return {
        "status": "benchmarks router working"
    }

@router.get("/{benchmark_id}/summary")
def benchmark_summary(
    benchmark_id: int,
    db: Session = Depends(get_db)
):

    benchmark = db.query(Benchmark).filter(
        Benchmark.id == benchmark_id
    ).first()
    if benchmark is None:
        return {
        "error": "Benchmark not found"
    }

    testcases = db.query(TestCase).filter(
        TestCase.benchmark_id == benchmark_id
    ).all()

    total_questions = len(testcases)

    runs = db.query(Run).filter(
        Run.benchmark_id == benchmark_id
    ).all()

    total_runs = len(runs)

    results = []

    for run in runs:

        run_results = db.query(Result).filter(
            Result.run_id == run.id
        ).all()

        results.extend(run_results)

    if len(results) > 0:

        average_score = sum(
            result.score
            for result in results
        ) / len(results)

    else:

        average_score = 0

    return {
        "benchmark_name": benchmark.name,
        "total_questions": total_questions,
        "total_runs": total_runs,
        "total_results": len(results),
        "average_score": round(
            average_score,
            2
        )
    }




@router.post("/")
def create_benchmark(
    benchmark: BenchmarkCreate,
    db: Session = Depends(get_db)
):
    db_benchmark = Benchmark(
        name=benchmark.name,
        description=benchmark.description
    )

    db.add(db_benchmark)
    db.commit()
    db.refresh(db_benchmark)

    return db_benchmark

@router.get("/{benchmark_id}")
def get_benchmark(
    benchmark_id: int,
    db: Session = Depends(get_db)
):
    return db.query(Benchmark).filter(
        Benchmark.id == benchmark_id
    ).first()