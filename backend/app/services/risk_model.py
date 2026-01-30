def calculate_risk_score(payload: dict) -> float:
    score = 0.0

    credit_score = payload["credit_score"]
    monthly_income = payload["monthly_income"]
    existing_emi = payload["existing_emi"]
    loan_amount = payload["loan_amount"]
    tenure_months = payload["tenure_months"]
    missed_payments = payload["missed_payments"]
    experience_months = payload["experience_months"]
    employment_type = payload["employment_type"].strip().lower()

    if credit_score < 550:
        score += 35
    elif credit_score < 650:
        score += 25
    elif credit_score < 750:
        score += 12
    else:
        score += 5

    if monthly_income <= 0:
        score += 30
    else:
        emi_ratio = existing_emi / monthly_income

        if emi_ratio >= 0.6:
            score += 25
        elif emi_ratio >= 0.45:
            score += 18
        elif emi_ratio >= 0.3:
            score += 10
        else:
            score += 4

    monthly_new_emi = loan_amount / max(tenure_months, 1)
    projected_emi_ratio = (existing_emi + monthly_new_emi) / max(monthly_income, 1)

    if projected_emi_ratio >= 0.7:
        score += 20
    elif projected_emi_ratio >= 0.55:
        score += 14
    elif projected_emi_ratio >= 0.4:
        score += 8
    else:
        score += 3

    if missed_payments >= 3:
        score += 20
    elif missed_payments == 2:
        score += 14
    elif missed_payments == 1:
        score += 8
    else:
        score += 0

    if employment_type in {"self-employed", "self employed", "business"}:
        score += 6

    if experience_months < 6:
        score += 8
    elif experience_months < 12:
        score += 5
    else:
        score += 2

    if score < 0:
        score = 0
    if score > 100:
        score = 100

    return round(score, 2)


def make_decision(risk_score: float) -> str:
    if risk_score >= 60:
        return "REJECT"
    return "APPROVE"
