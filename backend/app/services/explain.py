def generate_reasons(payload: dict, risk_score: float) -> list[str]:
    reasons = []

    credit_score = payload["credit_score"]
    monthly_income = payload["monthly_income"]
    existing_emi = payload["existing_emi"]
    missed_payments = payload["missed_payments"]
    loan_amount = payload["loan_amount"]
    tenure_months = payload["tenure_months"]

    if credit_score < 650:
        reasons.append("Credit score is below the preferred threshold for low-risk approval.")
    else:
        reasons.append("Credit score is in an acceptable range for loan evaluation.")

    if monthly_income > 0:
        emi_ratio = existing_emi / monthly_income
        if emi_ratio >= 0.5:
            reasons.append("Existing EMI burden is high compared to monthly income.")
        elif emi_ratio >= 0.3:
            reasons.append("Existing EMI burden is moderate compared to monthly income.")
        else:
            reasons.append("Existing EMI burden is low compared to monthly income.")

    monthly_new_emi = loan_amount / max(tenure_months, 1)
    projected_emi_ratio = (existing_emi + monthly_new_emi) / max(monthly_income, 1)

    if projected_emi_ratio >= 0.6:
        reasons.append("Loan amount and tenure may cause a high projected repayment burden.")
    else:
        reasons.append("Projected repayment burden looks manageable based on income and tenure.")

    if missed_payments > 0:
        reasons.append("Past missed payments increase default risk.")
    else:
        reasons.append("No missed payments observed, which is a positive repayment signal.")

    if risk_score >= 60:
        reasons.append("Overall risk is high, so the application is not recommended for approval.")
    else:
        reasons.append("Overall risk is acceptable, so approval is recommended.")

    return reasons[:5]
