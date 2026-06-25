from fastapi import FastAPI
from app.db.base import Base
from app.db.database import engine
from app.models.benchmark import Benchmark
print("MAIN LOADED")
from app.api.benchmark import router as benchmark_router
from app.models.testcase import TestCase
from app.api.testcase import router as testcase_router
from app.api.run import router as run_router
from app.api.result import router as result_router
from app.models.result import Result
print("ROUTER IMPORTED")
# Create database tables
Base.metadata.create_all(bind=engine)

# Create FastAPI application
app = FastAPI(
    title="Enterprise AI Evaluation Platform"
)
app.include_router(
    benchmark_router,
    prefix="/benchmarks",
    tags=["benchmarks"]
)
app.include_router(
    testcase_router,
    prefix="/testcases",
    tags=["testcases"]
)
print("ROUTER REGISTERED")
app.include_router(
    run_router,
    prefix="/runs",
    tags=["runs"]
)
app.include_router(
    result_router,
    prefix="/results",
    tags=["results"]
)
@app.get("/")
def root():
    return {
        "message": "Enterprise AI Evaluation Platform"
    }