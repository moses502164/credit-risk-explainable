from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from ..database import get_db
from ..schemas import LoanApplicationCreate, LoanPredictionResponse
from ..crud import create_loan_application
from ..services.risk_model import calculate_risk_score, make_decision
from ..services.explain import generate_reasons
from ..services.suggestions import generate_rule_based_suggestions, generate_budget_plan_llm

router = APIRouter()


@router.post("/predict", response_model=LoanPredictionResponse)
def predict(payload: LoanApplicationCreate, db: Session = Depends(get_db)):
    payload_dict = payload.model_dump()

    risk_score = calculate_risk_score(payload_dict)
    decision = make_decision(risk_score)
    reasons = generate_reasons(payload_dict, risk_score)

    suggestions = generate_rule_based_suggestions(payload_dict, risk_score)
    budget_plan = generate_budget_plan_llm(payload_dict, risk_score)

    to_store = {
        **payload_dict,
        "risk_score": risk_score,
        "decision": decision
    }

    create_loan_application(db, to_store)

    return {
        "decision": decision,
        "risk_score": risk_score,
        "reasons": reasons,
        "suggestions": suggestions,
        "budget_plan": budget_plan
    }
