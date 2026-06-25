from sqlalchemy import Column
from sqlalchemy import Integer
from sqlalchemy import String
from sqlalchemy import ForeignKey

from app.db.base import Base


class TestCase(Base):
    __tablename__ = "test_cases"

    id = Column(Integer, primary_key=True, index=True)

    benchmark_id = Column(
        Integer,
        ForeignKey("benchmarks.id")
    )

    question = Column(String, nullable=False)

    expected_answer = Column(
        String,
        nullable=False
    )