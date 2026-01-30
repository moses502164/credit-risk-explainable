from sqlalchemy import Column, Integer, String, Float, DateTime
from datetime import datetime

from .database import Base


class LoanApplication(Base):
    __tablename__ = "loan_applications"

    id = Column(Integer, primary_key=True, index=True)

    name = Column(String, nullable=False)
    age = Column(Integer, nullable=False)
    monthly_income = Column(Float, nullable=False)

    employment_type = Column(String, nullable=False)
    experience_months = Column(Integer, nullable=False)

    loan_amount = Column(Float, nullable=False)
    tenure_months = Column(Integer, nullable=False)

    existing_emi = Column(Float, nullable=False)
    credit_score = Column(Integer, nullable=False)
    missed_payments = Column(Integer, nullable=False)

    decision = Column(String, nullable=False)
    risk_score = Column(Float, nullable=False)

    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)
