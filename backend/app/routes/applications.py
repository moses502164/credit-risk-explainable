from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from ..database import get_db
from ..schemas import LoanApplicationOut
from ..crud import list_loan_applications

router = APIRouter()


@router.get("/applications", response_model=list[LoanApplicationOut])
def get_applications(db: Session = Depends(get_db)):
    return list_loan_applications(db, limit=100)
