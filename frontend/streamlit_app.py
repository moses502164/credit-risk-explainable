import streamlit as st
import pandas as pd

from components.api_client import predict, fetch_applications

st.set_page_config(page_title="Credit Risk Tool", page_icon="💳", layout="wide")


def inject_css():
    st.markdown(
        """
        <style>
        .stApp {
            background: radial-gradient(circle at top left, rgba(120, 80, 255, 0.28), transparent 45%),
                        radial-gradient(circle at bottom right, rgba(0, 220, 255, 0.22), transparent 45%),
                        linear-gradient(135deg, rgba(10, 12, 20, 1), rgba(6, 8, 16, 1));
        }

        .main {
            padding-top: 12px;
        }

        .title-box {
            background: linear-gradient(135deg, rgba(120, 80, 255, 0.22), rgba(0, 220, 255, 0.14));
            border: 1px solid rgba(255,255,255,0.14);
            border-radius: 22px;
            padding: 18px 18px;
            box-shadow: 0 12px 40px rgba(0,0,0,0.45);
            margin-bottom: 18px;
        }

        .title-box h1 {
            margin: 0;
            font-size: 34px;
            font-weight: 900;
            letter-spacing: 0.6px;
        }

        .title-chip {
            display: inline-block;
            margin-top: 10px;
            padding: 6px 12px;
            border-radius: 999px;
            font-size: 12px;
            font-weight: 700;
            color: rgba(255,255,255,0.9);
            border: 1px solid rgba(255,255,255,0.14);
            background: rgba(255,255,255,0.06);
        }

        .section-card {
            background: linear-gradient(135deg, rgba(255,255,255,0.07), rgba(255,255,255,0.03));
            border: 1px solid rgba(255,255,255,0.12);
            border-radius: 22px;
            padding: 16px 16px;
            box-shadow: 0 10px 35px rgba(0,0,0,0.30);
        }

        .metric-card {
            background: linear-gradient(135deg, rgba(255,255,255,0.10), rgba(255,255,255,0.03));
            border: 1px solid rgba(255,255,255,0.14);
            border-radius: 22px;
            padding: 16px 16px;
            box-shadow: 0 12px 38px rgba(0,0,0,0.35);
        }

        .big-decision {
            font-size: 30px;
            font-weight: 900;
            margin-bottom: 6px;
        }

        .risk-score {
            font-size: 20px;
            font-weight: 800;
            opacity: 0.95;
        }

        .badge {
            display: inline-block;
            padding: 6px 12px;
            border-radius: 999px;
            font-size: 12px;
            font-weight: 800;
            border: 1px solid rgba(255,255,255,0.16);
            background: rgba(255,255,255,0.06);
            margin-left: 10px;
            transform: translateY(-2px);
        }

        .bar-wrap {
            margin-top: 12px;
            width: 100%;
            height: 12px;
            border-radius: 999px;
            background: rgba(255,255,255,0.10);
            border: 1px solid rgba(255,255,255,0.10);
            overflow: hidden;
        }

        .bar-fill {
            height: 100%;
            width: 0%;
            border-radius: 999px;
            background: linear-gradient(90deg, rgba(0, 220, 255, 0.85), rgba(120, 80, 255, 0.85));
        }

        .reasons-box {
            margin-top: 14px;
            background: rgba(255,255,255,0.04);
            border: 1px solid rgba(255,255,255,0.10);
            border-radius: 18px;
            padding: 12px 12px;
        }

        div[data-testid="stForm"] {
            background: linear-gradient(135deg, rgba(255,255,255,0.07), rgba(255,255,255,0.02));
            border: 1px solid rgba(255,255,255,0.12);
            border-radius: 22px;
            padding: 16px;
        }

        .stButton>button {
            border-radius: 14px;
            padding: 10px 14px;
            font-weight: 800;
            border: 1px solid rgba(255,255,255,0.18);
            background: linear-gradient(135deg, rgba(120, 80, 255, 0.75), rgba(0, 220, 255, 0.55));
        }

        .stButton>button:hover {
            border: 1px solid rgba(255,255,255,0.28);
            filter: brightness(1.07);
        }

        div[data-testid="stDataFrame"] {
            background: rgba(255,255,255,0.02);
            border-radius: 18px;
            border: 1px solid rgba(255,255,255,0.10);
            padding: 10px;
        }
        </style>
        """,
        unsafe_allow_html=True
    )


inject_css()

st.markdown(
    """
    <div class="title-box">
        <h1>💳 Explainable Credit Risk Assessment Tool</h1>
        <span class="title-chip">DON'T RISK ANYMORE, WE GOT YOU</span>
    </div>
    """,
    unsafe_allow_html=True
)

left, right = st.columns([1.05, 0.95], gap="large")

with left:
    st.markdown('<div class="section-card">', unsafe_allow_html=True)
    st.subheader("📝 Applicant Details")

    with st.form("predict_form"):
        name = st.text_input("Name", value="Moses")
        age = st.number_input("Age", min_value=18, max_value=100, value=22)

        col_a, col_b = st.columns(2)
        with col_a:
            monthly_income = st.number_input("Monthly Income (₹)", min_value=1.0, value=30000.0, step=1000.0)
        with col_b:
            credit_score = st.number_input("Credit Score (300-900)", min_value=300, max_value=900, value=710)

        col_c, col_d = st.columns(2)
        with col_c:
            employment_type = st.selectbox("Employment Type", ["Salaried", "Self-employed"])
        with col_d:
            experience_months = st.number_input("Experience (months)", min_value=0, value=12)

        col_e, col_f = st.columns(2)
        with col_e:
            loan_amount = st.number_input("Loan Amount Requested (₹)", min_value=1000.0, value=200000.0, step=5000.0)
        with col_f:
            tenure_months = st.number_input("Tenure (months)", min_value=1, value=24)

        col_g, col_h = st.columns(2)
        with col_g:
            existing_emi = st.number_input("Existing EMI (₹)", min_value=0.0, value=4000.0, step=500.0)
        with col_h:
            missed_payments = st.number_input("Missed Payments (count)", min_value=0, value=0)

        submitted = st.form_submit_button("🔍 Predict Risk")

    st.markdown("</div>", unsafe_allow_html=True)

    if submitted:
        payload = {
            "name": name,
            "age": int(age),
            "monthly_income": float(monthly_income),
            "employment_type": employment_type,
            "experience_months": int(experience_months),
            "loan_amount": float(loan_amount),
            "tenure_months": int(tenure_months),
            "existing_emi": float(existing_emi),
            "credit_score": int(credit_score),
            "missed_payments": int(missed_payments),
        }

        st.session_state["last_payload"] = payload

        with st.spinner("Scoring application..."):
            result = predict(payload)

        st.session_state["last_result"] = result

with right:
    st.markdown('<div class="section-card">', unsafe_allow_html=True)
    st.subheader("📊 Decision & Explanation")

    if "last_result" not in st.session_state:
        st.info("Fill the form and click **Predict Risk** to see results.")
    else:
        res = st.session_state["last_result"]

        decision = res["decision"]
        risk_score = float(res["risk_score"])
        reasons = res.get("reasons", [])
        suggestions = res.get("suggestions", [])
        budget_plan = res.get("budget_plan", {})

        badge_color = "#22c55e" if decision == "APPROVE" else "#ef4444"
        badge_text = "Low Risk ✅" if decision == "APPROVE" else "High Risk ⚠️"

        st.markdown(
            f"""
            <div class="metric-card">
                <div class="big-decision">
                    Decision: <span style="color:{badge_color};">{decision}</span>
                    <span class="badge" style="color:{badge_color};">{badge_text}</span>
                </div>
                <div class="risk-score">Risk Score: {risk_score}%</div>
                <div class="bar-wrap">
                    <div class="bar-fill" style="width:{min(max(risk_score, 0), 100)}%;"></div>
                </div>
                <div class="reasons-box">
                    <div style="font-weight:850; margin-bottom:6px;">Top Reasons</div>
                    <ul style="margin:0; padding-left:18px;">
                        {''.join([f'<li style="margin-bottom:6px;">{r}</li>' for r in reasons])}
                    </ul>
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )

        st.markdown("### ✅ Smart Suggestions to Reduce Risk")
        if len(suggestions) == 0:
            st.info("No suggestions returned.")
        else:
            for s in suggestions:
                st.markdown(f"- {s}")

        st.markdown("### 📌 AI Budget Plan")

        if isinstance(budget_plan, dict):
            summary = budget_plan.get("summary", "")
            action_steps = budget_plan.get("action_steps", [])
            targets = budget_plan.get("suggested_targets", {})
            monthly = budget_plan.get("monthly_budget_plan", {})

            if summary:
                st.success(summary)

            if action_steps:
                st.markdown("**Action Steps:**")
                for a in action_steps:
                    st.markdown(f"- {a}")

            t1, t2, t3 = st.columns(3)
            with t1:
                st.metric("Max Safe Total EMI", f"₹{targets.get('max_safe_total_emi', '—')}")
            with t2:
                st.metric("Suggested New Loan EMI", f"₹{targets.get('suggested_new_loan_emi', '—')}")
            with t3:
                st.metric("Suggested Tenure (months)", f"{targets.get('suggested_tenure_months', '—')}")

            m1, m2, m3, m4 = st.columns(4)
            with m1:
                st.metric("Income", f"₹{monthly.get('income', '—')}")
            with m2:
                st.metric("Existing EMI", f"₹{monthly.get('existing_emi', '—')}")
            with m3:
                st.metric("New Loan EMI", f"₹{monthly.get('new_loan_emi', '—')}")
            with m4:
                st.metric("Savings Buffer", f"₹{monthly.get('savings_buffer', '—')}")

        st.markdown("### 📄 Download Report")

        if "last_result" in st.session_state and "last_payload" in st.session_state:
            inp = st.session_state["last_payload"]
            reasons_list = res.get("reasons", [])
            suggestions_list = res.get("suggestions", [])
            budget_plan_obj = res.get("budget_plan", {})

            html = f"""
            <html>
            <head>
                <meta charset="utf-8">
                <title>Credit Risk Report</title>
            </head>
            <body style="font-family:Arial; padding:20px;">
                <h2>Credit Risk Assessment Report</h2>

                <h3>Applicant Info</h3>
                <ul>
                    <li><b>Name:</b> {inp.get("name")}</li>
                    <li><b>Age:</b> {inp.get("age")}</li>
                    <li><b>Monthly Income:</b> ₹{inp.get("monthly_income")}</li>
                    <li><b>Employment:</b> {inp.get("employment_type")}</li>
                    <li><b>Experience (months):</b> {inp.get("experience_months")}</li>
                    <li><b>Loan Amount:</b> ₹{inp.get("loan_amount")}</li>
                    <li><b>Tenure:</b> {inp.get("tenure_months")} months</li>
                    <li><b>Existing EMI:</b> ₹{inp.get("existing_emi")}</li>
                    <li><b>Credit Score:</b> {inp.get("credit_score")}</li>
                    <li><b>Missed Payments:</b> {inp.get("missed_payments")}</li>
                </ul>

                <h3>Decision</h3>
                <p><b>Decision:</b> {res.get("decision")}</p>
                <p><b>Risk Score:</b> {res.get("risk_score")}%</p>

                <h3>Reasons</h3>
                <ul>
                    {''.join([f"<li>{x}</li>" for x in reasons_list])}
                </ul>

                <h3>Suggestions</h3>
                <ul>
                    {''.join([f"<li>{x}</li>" for x in suggestions_list])}
                </ul>

                <h3>Budget Plan</h3>
                <pre style="background:#f4f4f4; padding:12px; border-radius:8px;">{budget_plan_obj}</pre>
            </body>
            </html>
            """

            st.download_button(
                label="⬇️ Download HTML Report",
                data=html,
                file_name="credit_risk_report.html",
                mime="text/html"
            )

    st.markdown("</div>", unsafe_allow_html=True)

st.divider()

st.subheader("🧪 What-If Simulator (Try changing values)")

if "last_result" not in st.session_state or "last_payload" not in st.session_state:
    st.info("Run a prediction first, then use the simulator.")
else:
    base_inputs = st.session_state["last_payload"]

    s1, s2, s3, s4 = st.columns(4)

    with s1:
        sim_income = st.slider(
            "Income (₹)",
            min_value=1_000,
            max_value=200_000,
            value=int(base_inputs["monthly_income"]),
            step=500
        )
    with s2:
        sim_loan = st.slider(
            "Loan Amount (₹)",
            min_value=1_000,
            max_value=2_000_000,
            value=int(base_inputs["loan_amount"]),
            step=5_000
        )
    with s3:
        sim_tenure = st.slider(
            "Tenure (months)",
            min_value=1,
            max_value=120,
            value=int(base_inputs["tenure_months"]),
            step=1
        )
    with s4:
        sim_emi = st.slider(
            "Existing EMI (₹)",
            min_value=0,
            max_value=100_000,
            value=int(base_inputs["existing_emi"]),
            step=500
        )

    simulate_payload = dict(base_inputs)
    simulate_payload["monthly_income"] = float(sim_income)
    simulate_payload["loan_amount"] = float(sim_loan)
    simulate_payload["tenure_months"] = int(sim_tenure)
    simulate_payload["existing_emi"] = float(sim_emi)

    if st.button("⚡ Simulate Now"):
        with st.spinner("Simulating..."):
            sim_result = predict(simulate_payload)

        st.markdown("### ✅ Simulation Result")
        st.write(f"**Decision:** {sim_result.get('decision')}")
        st.write(f"**Risk Score:** {sim_result.get('risk_score')}%")

        st.markdown("**Top Reasons:**")
        for r in sim_result.get("reasons", []):
            st.markdown(f"- {r}")

        st.markdown("**Suggestions:**")
        for s in sim_result.get("suggestions", []):
            st.markdown(f"- {s}")

st.divider()

st.subheader("🗂️ Application History (Last 100)")
try:
    apps = fetch_applications()
    if len(apps) == 0:
        st.warning("No applications found yet. Run a prediction first.")
    else:
        df = pd.DataFrame(apps)
        show_cols = [
            "id",
            "name",
            "monthly_income",
            "credit_score",
            "loan_amount",
            "tenure_months",
            "existing_emi",
            "decision",
            "risk_score",
        ]
        existing = [c for c in show_cols if c in df.columns]
        st.dataframe(df[existing], use_container_width=True)
except Exception as e:
    st.error(f"Could not fetch applications: {e}")
