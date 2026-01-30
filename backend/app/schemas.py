from pydantic import BaseModel, Field


class LoanApplicationCreate(BaseModel):
    name: str = Field(..., min_length=1)
    age: int = Field(..., ge=18, le=100)
    monthly_income: float = Field(..., gt=0)

    employment_type: str = Field(..., min_length=1)
    experience_months: int = Field(..., ge=0)

    loan_amount: float = Field(..., gt=0)
    tenure_months: int = Field(..., ge=1)

    existing_emi: float = Field(..., ge=0)
    credit_score: int = Field(..., ge=300, le=900)
    missed_payments: int = Field(..., ge=0)


class LoanPredictionResponse(BaseModel):
    decision: str
    risk_score: float
    reasons: list[str]


class LoanApplicationOut(BaseModel):
    id: int
    name: str
    age: int
    monthly_income: float

    employment_type: str
    experience_months: int

    loan_amount: float
    tenure_months: int

    existing_emi: float
    credit_score: int
    missed_payments: int

    decision: str
    risk_score: float

    class Config:
        from_attributes = True

class LoanPredictionResponse(BaseModel):
    decision: str
    risk_score: float
    reasons: list[str]
    suggestions: list[str]
    budget_plan: dict
