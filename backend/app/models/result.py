from sqlalchemy import Column
from sqlalchemy import Integer
from sqlalchemy import String
from sqlalchemy import ForeignKey

from app.db.base import Base


class Result(Base):
    __tablename__ = "results"

    id = Column(Integer, primary_key=True)

    run_id = Column(
        Integer,
        ForeignKey("runs.id")
    )

    testcase_id = Column(
        Integer,
        ForeignKey("test_cases.id")
    )

    model_response = Column(
        String,
        nullable=False
    )

    score = Column(Integer)