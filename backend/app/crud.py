from sqlalchemy.orm import Session

from .models import LoanApplication


def create_loan_application(
    db: Session,
    data: dict
) -> LoanApplication:
    obj = LoanApplication(**data)
    db.add(obj)
    db.commit()
    db.refresh(obj)
    return obj


def list_loan_applications(db: Session, limit: int = 50) -> list[LoanApplication]:
    return (
        db.query(LoanApplication)
        .order_by(LoanApplication.id.desc())
        .limit(limit)
        .all()
    )
