from groq import Groq
import os
from dotenv import load_dotenv

load_dotenv()


def generate_rule_based_suggestions(payload: dict, risk_score: float) -> list[str]:
    suggestions = []

    monthly_income = float(payload["monthly_income"])
    existing_emi = float(payload["existing_emi"])
    credit_score = int(payload["credit_score"])
    missed_payments = int(payload["missed_payments"])
    loan_amount = float(payload["loan_amount"])
    tenure_months = int(payload["tenure_months"])

    emi_ratio = existing_emi / monthly_income if monthly_income > 0 else 1.0
    monthly_new_emi = loan_amount / max(tenure_months, 1)
    projected_emi_ratio = (existing_emi + monthly_new_emi) / max(monthly_income, 1)

    max_safe_total_emi = monthly_income * 0.40
    recommended_new_emi = max(max_safe_total_emi - existing_emi, 0)

    if credit_score < 650:
        suggestions.append("Improve your credit score by avoiding missed payments and keeping credit usage low.")
    else:
        suggestions.append("Maintain your credit score by paying EMIs on time and keeping utilization stable.")

    if missed_payments > 0:
        suggestions.append("Enable auto-debit reminders to avoid missed payments and improve repayment trust.")

    if emi_ratio >= 0.5:
        suggestions.append("Your existing EMI burden is high. Try reducing EMIs or increasing income.")
    elif emi_ratio >= 0.35:
        suggestions.append("Try keeping total EMI below 40% of income for safer approval.")
    else:
        suggestions.append("Your EMI burden is low, which is a positive factor.")

    if projected_emi_ratio >= 0.6:
        suggestions.append("Reduce the loan amount or increase tenure to lower monthly burden.")
    else:
        suggestions.append("Projected repayment burden looks manageable.")

    if recommended_new_emi > 0:
        safe_loan_amount = recommended_new_emi * max(tenure_months, 1)
        suggestions.append(f"A safer monthly EMI for the new loan could be around ₹{int(recommended_new_emi)}.")
        if safe_loan_amount < loan_amount:
            suggestions.append(f"Consider loan amount closer to ₹{int(safe_loan_amount)} for better approval odds.")

    if risk_score >= 60:
        suggestions.append("Try again after 1–2 months of improvement (lower EMI + consistent payments).")

    return suggestions[:6]


def generate_budget_plan_llm(payload: dict, risk_score: float) -> dict:
    api_key = os.getenv("GROQ_API_KEY")
    if not api_key:
        return {
            "summary": "AI budget plan unavailable (missing API key).",
            "action_steps": [],
            "suggested_targets": {},
            "monthly_budget_plan": {}
        }

    try:
        monthly_income = float(payload["monthly_income"])
        existing_emi = float(payload["existing_emi"])
        loan_amount = float(payload["loan_amount"])
        tenure_months = int(payload["tenure_months"])
        credit_score = int(payload["credit_score"])
        missed_payments = int(payload["missed_payments"])

        monthly_new_emi = loan_amount / max(tenure_months, 1)
        projected_total_emi = existing_emi + monthly_new_emi

        max_safe_total_emi = monthly_income * 0.40
        suggested_new_emi = max(max_safe_total_emi - existing_emi, 0)
        buffer = max(monthly_income - projected_total_emi, 0)

        client = Groq(api_key=api_key)

        prompt = f"""
Return ONLY valid JSON. No extra words.

{{
  "summary": "...",
  "action_steps": ["...", "...", "...", "..."],
  "suggested_targets": {{
    "max_safe_total_emi": number,
    "suggested_new_loan_emi": number,
    "suggested_loan_amount": number,
    "suggested_tenure_months": number
  }},
  "monthly_budget_plan": {{
    "income": number,
    "existing_emi": number,
    "new_loan_emi": number,
    "savings_buffer": number
  }}
}}

Inputs:
risk_score={risk_score}
monthly_income={monthly_income}
existing_emi={existing_emi}
loan_amount={loan_amount}
tenure_months={tenure_months}
credit_score={credit_score}
missed_payments={missed_payments}

Derived:
new_loan_emi={monthly_new_emi}
projected_total_emi={projected_total_emi}
max_safe_total_emi={max_safe_total_emi}
suggested_new_emi={suggested_new_emi}
buffer={buffer}
"""

        r = client.chat.completions.create(
            model="llama-3.1-70b-versatile",
            messages=[{"role": "user", "content": prompt}],
            temperature=0.2
        )

        content = r.choices[0].message.content.strip()

        import json
        return json.loads(content)

    except Exception:
        monthly_income = float(payload["monthly_income"])
        existing_emi = float(payload["existing_emi"])
        loan_amount = float(payload["loan_amount"])
        tenure_months = int(payload["tenure_months"])

        monthly_new_emi = loan_amount / max(tenure_months, 1)
        projected_total_emi = existing_emi + monthly_new_emi

        max_safe_total_emi = monthly_income * 0.40
        suggested_new_emi = max(max_safe_total_emi - existing_emi, 0)
        buffer = max(monthly_income - projected_total_emi, 0)

        return {
            "summary": "Here are practical steps to reduce risk and improve approval chances.",
            "action_steps": [
                "Keep total EMI below 40% of income",
                "Avoid missed payments for the next 2–3 months",
                "Reduce loan amount or increase tenure to reduce EMI",
                "Avoid taking new debt temporarily"
            ],
            "suggested_targets": {
                "max_safe_total_emi": int(max_safe_total_emi),
                "suggested_new_loan_emi": int(suggested_new_emi),
                "suggested_loan_amount": int(loan_amount),
                "suggested_tenure_months": int(tenure_months)
            },
            "monthly_budget_plan": {
                "income": int(monthly_income),
                "existing_emi": int(existing_emi),
                "new_loan_emi": int(monthly_new_emi),
                "savings_buffer": int(buffer)
            }
        }
