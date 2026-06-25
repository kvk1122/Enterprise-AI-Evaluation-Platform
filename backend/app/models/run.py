from sqlalchemy import Column
from sqlalchemy import Integer
from sqlalchemy import String
from sqlalchemy import ForeignKey

from app.db.base import Base


class Run(Base):
    __tablename__ = "runs"

    id = Column(Integer, primary_key=True, index=True)

    benchmark_id = Column(
        Integer,
        ForeignKey("benchmarks.id")
    )

    model_name = Column(
        String,
        nullable=False
    )

    status = Column(
        String,
        default="pending"
    )