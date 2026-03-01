import streamlit as st
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib.units import inch
from io import BytesIO

st.set_page_config(page_title="Mahal Analytics", layout="wide")
st.markdown("""
<style>

/* Main background */
[data-testid="stAppViewContainer"] {
    background-color: #F9FAFB;
}

/* Sidebar */
[data-testid="stSidebar"] {
    background-color: #FFFFFF;
    border-right: 1px solid #E5E7EB;
}

/* Executive metric container */
[data-testid="stMetric"] {
    background-color: #FFFFFF;
    padding: 25px;
    border-radius: 16px;
    border: 1px solid #E5E7EB;
    box-shadow: 0px 8px 20px rgba(0, 0, 0, 0.06);
    transition: 0.2s ease-in-out;
}

/* Hover effect */
[data-testid="stMetric"]:hover {
    transform: translateY(-4px);
    box-shadow: 0px 12px 28px rgba(0, 0, 0, 0.10);
}

/* Metric value */
[data-testid="stMetricValue"] {
    font-size: 28px;
    font-weight: 700;
    color: #2563EB;
}

/* Metric label */
[data-testid="stMetricLabel"] {
    font-size: 14px;
    color: #6B7280;
}

/* Buttons */
.stButton>button {
    background-color: #2563EB;
    color: white;
    border-radius: 10px;
    font-weight: 600;
    padding: 8px 18px;
}

.stButton>button:hover {
    background-color: #1D4ED8;
}

</style>
""", unsafe_allow_html=True)
# Sidebar Navigation
st.sidebar.markdown("## Mahal Analytics")
st.sidebar.markdown("Business Intelligence System")
st.sidebar.markdown("---")

menu = st.sidebar.radio(
    "",
    [
        "Home",
        "About",
        "Business Analysis",
        "Risk Intelligence",
        "Strategic Insights",
        "Smart Alerts"
    ]
)
# ---------------- HOME ----------------
# ---------------- HOME ----------------
if menu == "Home":

    st.markdown("""
    <div style="padding: 40px 0;">
        <h1 style="font-size: 48px; font-weight: 800; margin-bottom: 10px;">
            Mahal Analytics
        </h1>
        <h3 style="color: #2563EB; font-weight: 600; margin-bottom: 25px;">
            Business Health Intelligence Platform
        </h3>
        <p style="font-size: 18px; color: #4B5563; max-width: 800px;">
            Transform raw financial data into structured performance intelligence.
            Mahal Analytics evaluates profitability, liquidity resilience, and growth momentum
            using a multi-layer weighted scoring framework designed for modern small businesses.
        </p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("---")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown("### 📊 Profitability Intelligence")
        st.write("Measure margin strength, cost discipline, and operational efficiency.")

    with col2:
        st.markdown("### 💧 Cash Stability Assessment")
        st.write("Evaluate liquidity coverage and financial sustainability.")

    with col3:
        st.markdown("### 📈 Growth Performance Analysis")
        st.write("Track expansion momentum and revenue trajectory.")
        st.markdown("---")

    st.markdown("""
    <div style="
        background-color: #FFFFFF;
        padding: 30px;
        border-radius: 16px;
        border: 1px solid #E5E7EB;
        box-shadow: 0px 8px 24px rgba(0, 0, 0, 0.06);
        margin-top: 30px;
    ">
        <h3 style="margin-bottom: 10px;">Ready to Evaluate Your Business Health?</h3>
        <p style="color: #6B7280; font-size: 16px;">
            Use Mahal Analytics to generate a structured financial performance score,
            risk classification, and strategic recommendations in seconds.
        </p>
    </div>
    """, unsafe_allow_html=True)
# ---------------- ABOUT ----------------
elif menu == "About":
    st.title("About Mahal Analytics")
    st.markdown("""
### About Mahal Analytics

**Mahal Analytics** is a structured Business Health Intelligence Platform developed to support data-driven financial decision-making for small and emerging businesses.

The system transforms raw financial inputs into measurable performance indicators using a multi-layer evaluation framework built on three core pillars:

• **Profitability Intelligence** – Evaluating margin strength, cost efficiency, and operational discipline.  
• **Cash Stability Assessment** – Measuring liquidity resilience and financial sustainability.  
• **Growth Performance Analysis** – Tracking revenue trends and expansion momentum.

Each pillar is scored using weighted normalization models to generate an integrated **Business Health Score**, providing a clear classification of financial condition and risk exposure.

Beyond scoring, the platform integrates:

• Risk Intelligence Monitoring  
• Performance-Based Strategic Recommendations  
• Automated Financial Alert Detection  

Mahal Analytics is designed as a scalable decision-support system aimed at improving financial transparency, operational efficiency, and long-term sustainability in small business environments.

This project demonstrates the integration of financial analytics, structured scoring systems, and intelligent rule-based modeling within a web-based decision intelligence platform.
""")
    st.markdown("---")

    col1, col2 = st.columns([1, 3])

    with col1:
        st.image("umsu_logo.png", width=120)

    with col2:
        st.markdown("**Developed by Mahmud Lawan**")
        st.write("Student at University of Muhammadiyah Sumatera Utara")
        st.write("Contact: lawanmahmudgurama@gmail.com")
# ---------------- BUSINESS ANALYSIS ----------------
elif menu == "Business Analysis":

    st.title("Business Analysis Input")

    business_name = st.text_input("Business Name")

    industry = st.selectbox(
        "Industry Type",
        ["Retail", "E-commerce", "Food & Beverage", "Services", "Other"]
    )

    currency = st.selectbox(
        "Currency",
        ["USD ($)", "NGN (₦ Naira)", "IDR (Rp)", "EUR (€)", "Other"]
    )

    st.subheader("Monthly Financial Data")

    st.markdown("## Month 1")

    m1_rev = st.number_input("Month 1 Revenue", min_value=0.0)
    m1_cogs = st.number_input("Month 1 Cost of Goods Sold", min_value=0.0)
    m1_exp = st.number_input("Month 1 Operating Expenses", min_value=0.0)
    m1_cash = st.number_input("Month 1 Available Cash", min_value=0.0)

    st.markdown("## Month 2")

    m2_rev = st.number_input("Month 2 Revenue", min_value=0.0)
    m2_cogs = st.number_input("Month 2 Cost of Goods Sold", min_value=0.0)
    m2_exp = st.number_input("Month 2 Operating Expenses", min_value=0.0)
    m2_cash = st.number_input("Month 2 Available Cash", min_value=0.0)

    st.markdown("## Month 3")

    m3_rev = st.number_input("Month 3 Revenue", min_value=0.0)
    m3_cogs = st.number_input("Month 3 Cost of Goods Sold", min_value=0.0)
    m3_exp = st.number_input("Month 3 Operating Expenses", min_value=0.0)
    m3_cash = st.number_input("Month 3 Available Cash", min_value=0.0)

    if st.button("Run Business Analysis"):

        # PROFIT
        p1 = m1_rev - m1_cogs - m1_exp
        p2 = m2_rev - m2_cogs - m2_exp
        p3 = m3_rev - m3_cogs - m3_exp

        avg_rev = (m1_rev + m2_rev + m3_rev) / 3
        avg_exp = (m1_exp + m2_exp + m3_exp) / 3
        avg_profit = (p1 + p2 + p3) / 3

        avg_margin = (avg_profit / avg_rev) * 100 if avg_rev > 0 else 0
        margin_score = 100 if avg_margin > 20 else 80 if avg_margin > 10 else 60 if avg_margin > 5 else 40 if avg_margin >= 0 else 0

        cost_ratio = ((m1_cogs + m2_cogs + m3_cogs) / 3) / avg_rev if avg_rev > 0 else 0
        expense_ratio = avg_exp / avg_rev if avg_rev > 0 else 0

        cost_score = 100 if cost_ratio <= 0.4 else 75 if cost_ratio <= 0.6 else 50 if cost_ratio <= 0.8 else 20
        expense_score = 100 if expense_ratio <= 0.15 else 75 if expense_ratio <= 0.3 else 50 if expense_ratio <= 0.5 else 20

        profitability_score = margin_score * 0.5 + cost_score * 0.25 + expense_score * 0.25

        # CASH
        avg_cash = (m1_cash + m2_cash + m3_cash) / 3
        expense_coverage_ratio = avg_cash / avg_exp if avg_exp > 0 else 0
        cash_score = 100 if expense_coverage_ratio >= 6 else 80 if expense_coverage_ratio >= 3 else 60 if expense_coverage_ratio >= 1.5 else 40 if expense_coverage_ratio >= 1 else 20

        # GROWTH
        rev_growth_1 = ((m2_rev - m1_rev) / m1_rev) * 100 if m1_rev > 0 else 0
        rev_growth_2 = ((m3_rev - m2_rev) / m2_rev) * 100 if m2_rev > 0 else 0
        avg_revenue_growth = (rev_growth_1 + rev_growth_2) / 2
        growth_score = 100 if avg_revenue_growth >= 20 else 80 if avg_revenue_growth >= 10 else 60 if avg_revenue_growth >= 5 else 40 if avg_revenue_growth >= 0 else 20

        # FINAL SCORE
        final_score = (
            profitability_score * 0.40 +
            cash_score * 0.35 +
            growth_score * 0.25
        )

        if final_score >= 80:
            health_status = "Excellent Business Condition"
        elif final_score >= 60:
            health_status = "Stable but Needs Optimization"
        elif final_score >= 40:
            health_status = "Moderate Risk Level"
        else:
            health_status = "High Business Risk"

        # STORE STATE
        st.session_state["final_score"] = final_score
        st.session_state["health_status"] = health_status
        st.session_state["profitability_score"] = profitability_score
        st.session_state["cash_score"] = cash_score
        st.session_state["growth_score"] = growth_score
        st.session_state["avg_margin"] = avg_margin
        st.session_state["expense_coverage_ratio"] = expense_coverage_ratio
        st.session_state["avg_revenue_growth"] = avg_revenue_growth
        st.session_state["avg_profit"] = avg_profit

                # ================= EXECUTIVE DASHBOARD =================

        st.markdown("""
        <div style="
            background-color: #FFFFFF;
            padding: 25px;
            border-radius: 16px;
            border: 1px solid #E5E7EB;
            box-shadow: 0px 6px 18px rgba(0, 0, 0, 0.06);
            margin-bottom: 25px;
        ">
        <h2 style="margin-bottom:20px;">Executive Performance Dashboard</h2>
        """, unsafe_allow_html=True)

        col1, col2, col3, col4 = st.columns(4)

        with col1:
            st.metric("Profitability Score", f"{profitability_score:.2f} / 100")

        with col2:
            st.metric("Cash Stability Score", f"{cash_score} / 100")

        with col3:
            st.metric("Growth Score", f"{growth_score} / 100")

        with col4:
            st.metric("Overall Health Score", f"{final_score:.2f} / 100")

        st.markdown("</div>", unsafe_allow_html=True)
 #isual Health Indicator
        st.markdown("---")
        st.subheader("Business Classification")
        st.write(f"Current Status: {health_status}")

        # Visual Health Indicator
        st.markdown("### Health Score Indicator")

        if final_score >= 80:
            st.success("🟢 Business Condition: Excellent")
        elif final_score >= 60:
            st.info("🟡 Business Condition: Stable")
        elif final_score >= 40:
            st.warning("🟠 Business Condition: Moderate Risk")
        else:
            st.error("🔴 Business Condition: High Risk")

        # ---------------- PDF REPORT GENERATION ----------------

        st.markdown("---")
        st.subheader("Download Professional Report")

        def generate_pdf():
            file_path = "Mahal_Analytics_Report.pdf"
            doc = SimpleDocTemplate(file_path)
            elements = []

            styles = getSampleStyleSheet()

            elements.append(Paragraph("Mahal Analytics - Business Health Report", styles["Title"]))
            elements.append(Spacer(1, 0.3 * inch))

            elements.append(Paragraph(f"Business Name: {business_name}", styles["Normal"]))
            elements.append(Paragraph(f"Industry: {industry}", styles["Normal"]))
            elements.append(Paragraph(f"Currency: {currency}", styles["Normal"]))
            elements.append(Spacer(1, 0.3 * inch))

            elements.append(Paragraph(f"Final Health Score: {final_score:.2f} / 100", styles["Normal"]))
            elements.append(Paragraph(f"Classification: {health_status}", styles["Normal"]))
            elements.append(Spacer(1, 0.3 * inch))

            elements.append(Paragraph(f"Profitability Score: {profitability_score:.2f}", styles["Normal"]))
            elements.append(Paragraph(f"Cash Stability Score: {cash_score}", styles["Normal"]))
            elements.append(Paragraph(f"Growth Score: {growth_score}", styles["Normal"]))

            doc.build(elements)
            return file_path

        pdf_file = generate_pdf()

        with open(pdf_file, "rb") as file:
            st.download_button(
                label="Download Business Health Report (PDF)",
                data=file,
                file_name="Mahal_Analytics_Report.pdf",
                mime="application/pdf"
            )

# ---------------- RISK INTELLIGENCE ----------------
elif menu == "Risk Intelligence":

    st.title("Risk Intelligence")

    if "final_score" in st.session_state:
        score = st.session_state["final_score"]
        status = st.session_state["health_status"]

        st.write(f"Current Score: {score:.2f} / 100")
        st.write(f"Classification: {status}")
    else:
        st.info("Run Business Analysis first.")

# ---------------- STRATEGIC INSIGHTS ----------------
elif menu == "Strategic Insights":

    st.title("Strategic Insights")

    if "final_score" in st.session_state:

        profitability = st.session_state["profitability_score"]
        cash = st.session_state["cash_score"]
        growth = st.session_state["growth_score"]

        if profitability < 40:
            st.warning("Profitability critically low. Immediate restructuring required.")
        elif profitability < 70:
            st.info("Profitability moderate. Optimization recommended.")
        else:
            st.success("Strong profitability.")

        if cash < 40:
            st.warning("Cash stability weak. Liquidity risk detected.")
        elif cash < 70:
            st.info("Cash position moderate.")
        else:
            st.success("Strong cash stability.")

        if growth < 40:
            st.warning("Growth momentum weak.")
        elif growth < 70:
            st.info("Moderate growth.")
        else:
            st.success("Strong growth trajectory.")

    else:
        st.info("Run Business Analysis first.")

# ---------------- SMART ALERTS ----------------
elif menu == "Smart Alerts":

    st.title("Smart Alerts")

    if "final_score" in st.session_state:

        alerts_triggered = False

        margin = st.session_state["avg_margin"]
        coverage = st.session_state["expense_coverage_ratio"]
        avg_profit = st.session_state["avg_profit"]

        if avg_profit < 0:
            st.error("🚨 Business operating at net loss.")
            alerts_triggered = True

        if margin < 5:
            st.warning("⚠ Low profit margin.")
            alerts_triggered = True

        if coverage < 1:
            st.error("🚨 Severe liquidity risk.")
            alerts_triggered = True

        if not alerts_triggered:
            st.success("No critical risks detected.")

    else:
        st.info("Run Business Analysis first.")