import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(
    page_title="Amanah Invest | Assignment 4",
    page_icon="🌙",
    layout="wide"
)

# -----------------------------
# Amanah Invest - Educational Prototype
# All figures and asset data are simulated for coursework.
# -----------------------------

st.title("🌙 Amanah Invest")
st.subheader("Invest with confidence. Grow with Shariah principles.")
st.write(
    "A Pakistan-focused, Shariah-conscious robo-advisory concept. "
    "This prototype demonstrates risk-based portfolio suggestions, "
    "illustrative investment growth, fee simulation and purification reporting."
)

st.info(
    "Educational prototype only — not financial advice, not an offer to invest, "
    "and not a licensed investment service. All assets, returns and screening "
    "figures shown here are simulated examples."
)

# Simulated assets and assumptions (not live market data)
ASSETS = pd.DataFrame(
    {
        "Asset": [
            "Shariah-screened equities",
            "Sukuk",
            "Gold",
            "Islamic money market fund",
        ],
        "Illustrative annual return (%)": [12.0, 8.0, 7.0, 6.0],
        "Illustrative risk level": ["High", "Medium", "Medium", "Low"],
        "Example allocation note": [
            "Diversified screened shares / Islamic ETFs",
            "Sukuk exposure",
            "Physical gold or approved commodity exposure",
            "Murabaha / Wakalah-based fund example",
        ],
    }
)

def get_allocation(risk_profile: str, horizon: int) -> dict:
    """Return illustrative asset weights based on risk profile and time horizon."""
    allocations = {
        "Conservative": {
            "Shariah-screened equities": 20,
            "Sukuk": 30,
            "Gold": 20,
            "Islamic money market fund": 30,
        },
        "Balanced": {
            "Shariah-screened equities": 40,
            "Sukuk": 25,
            "Gold": 20,
            "Islamic money market fund": 15,
        },
        "Growth": {
            "Shariah-screened equities": 60,
            "Sukuk": 15,
            "Gold": 15,
            "Islamic money market fund": 10,
        },
    }
    weights = allocations[risk_profile].copy()

    # A longer investment horizon permits a modest illustrative shift toward equities.
    if horizon >= 7 and risk_profile == "Balanced":
        weights["Shariah-screened equities"] += 5
        weights["Islamic money market fund"] -= 5
    elif horizon <= 2 and risk_profile == "Growth":
        weights["Shariah-screened equities"] -= 10
        weights["Islamic money market fund"] += 10
    return weights

def calculate_weighted_return(weights: dict) -> float:
    returns = ASSETS.set_index("Asset")["Illustrative annual return (%)"].to_dict()
    return sum(weights[asset] / 100 * returns[asset] for asset in weights)

def project_value(principal: float, annual_return: float, years: int) -> float:
    """Annual compounding illustration; excludes taxes, fees and market volatility."""
    return principal * ((1 + annual_return / 100) ** years)

# Three clear app areas using tabs
tab1, tab2, tab3 = st.tabs(
    ["1. Investor Profile & Portfolio", "2. Investment Projection", "3. Revenue & Shariah Report"]
)

with tab1:
    st.header("Investor profile")
    st.write("Enter sample investor details to receive an illustrative portfolio suggestion.")

    col1, col2, col3 = st.columns(3)
    with col1:
        investor_name = st.text_input("Investor name (optional)", value="Sample Investor")
        monthly_income = st.number_input(
            "Monthly income (PKR)", min_value=0, max_value=10000000,
            value=80000, step=5000
        )
    with col2:
        investment_amount = st.number_input(
            "Amount to invest (PKR)", min_value=1000, max_value=100000000,
            value=50000, step=1000
        )
        horizon = st.selectbox("Investment horizon (years)", [1, 2, 3, 5, 7, 10, 15], index=3)
    with col3:
        risk_profile = st.selectbox(
            "Risk profile", ["Conservative", "Balanced", "Growth"], index=1
        )
        experience = st.selectbox(
            "Investment experience", ["Beginner", "Some experience", "Experienced"]
        )

    weights = get_allocation(risk_profile, horizon)
    expected_return = calculate_weighted_return(weights)

    st.subheader("Suggested illustrative allocation")
    allocation_df = pd.DataFrame(
        [{"Asset": asset, "Allocation (%)": weight} for asset, weight in weights.items()]
    )
    st.dataframe(allocation_df, use_container_width=True, hide_index=True)

    fig, ax = plt.subplots()
    ax.pie(
        allocation_df["Allocation (%)"],
        labels=allocation_df["Asset"],
        autopct="%1.0f%%",
        startangle=90
    )
    ax.axis("equal")
    st.pyplot(fig)
    plt.close(fig)

    st.metric("Illustrative weighted annual return", f"{expected_return:.2f}%")
    st.caption(
        f"Profile generated for {investor_name or 'Sample Investor'}. "
        f"Monthly income entered: PKR {monthly_income:,.0f}. "
        f"Experience: {experience}. The allocation is a classroom simulation, not a recommendation."
    )

with tab2:
    st.header("Investment growth calculator")
    st.write("Estimate how a one-time investment could grow under a constant assumed return.")

    col1, col2 = st.columns(2)
    with col1:
        principal = st.number_input(
            "Initial investment (PKR)", min_value=1000, max_value=100000000,
            value=50000, step=1000, key="principal"
        )
        years = st.slider("Projection period (years)", min_value=1, max_value=20, value=5)
    with col2:
        custom_return = st.number_input(
            "Assumed annual return (%)", min_value=-50.0, max_value=50.0,
            value=float(expected_return), step=0.5
        )
        show_default = st.checkbox("Use portfolio's illustrative return", value=True)

    rate_used = expected_return if show_default else custom_return
    projection_rows = []
    for year in range(years + 1):
        projection_rows.append(
            {"Year": year, "Estimated value (PKR)": round(project_value(principal, rate_used, year), 2)}
        )
    projection_df = pd.DataFrame(projection_rows)

    final_value = project_value(principal, rate_used, years)
    col_a, col_b = st.columns(2)
    col_a.metric("Estimated value at end", f"PKR {final_value:,.0f}")
    col_b.metric("Illustrative gain / loss", f"PKR {final_value - principal:,.0f}")

    st.line_chart(projection_df.set_index("Year")["Estimated value (PKR)"])
    st.dataframe(projection_df, use_container_width=True, hide_index=True)
    st.caption(
        "This simplified compound-growth example assumes the same return every year. "
        "Actual investment values can rise or fall, and fees, taxes and inflation are excluded."
    )

with tab3:
    st.header("Platform revenue simulation")
    st.write("Amanah Invest's Assignment 3 concept uses a transparent annual advisory fee.")

    aum = st.number_input(
        "Average assets under management per customer (PKR)",
        min_value=1000, max_value=100000000, value=200000, step=5000
    )
    fee_rate = st.number_input(
        "Annual platform fee (%)", min_value=0.0, max_value=5.0,
        value=0.75, step=0.05
    )
    annual_revenue = aum * fee_rate / 100
    monthly_revenue = annual_revenue / 12

    # Cost assumptions mirror the illustrative Assignment 3 example.
    technology_cost = 400
    support_cost = 350
    governance_cost = 300
    total_cost = technology_cost + support_cost + governance_cost
    contribution = annual_revenue - total_cost

    c1, c2, c3 = st.columns(3)
    c1.metric("Annual gross platform fee", f"PKR {annual_revenue:,.0f}")
    c2.metric("Monthly equivalent", f"PKR {monthly_revenue:,.0f}")
    c3.metric("Contribution before other overheads/tax", f"PKR {contribution:,.0f}")

    revenue_df = pd.DataFrame(
        {
            "Item": [
                "Gross platform fee",
                "Technology, hosting and data",
                "Customer support and operations",
                "Compliance, audit and Shariah governance",
                "Estimated contribution",
            ],
            "Annual amount (PKR)": [
                annual_revenue, technology_cost, support_cost, governance_cost, contribution
            ],
        }
    )
    st.dataframe(revenue_df, use_container_width=True, hide_index=True)

    st.divider()
    st.header("Shariah screening & purification illustration")
    st.write(
        "The platform concept screens business activities and financial ratios under a "
        "methodology approved by an independent Shariah Supervisory Board."
    )

    col1, col2 = st.columns(2)
    with col1:
        non_permissible_income_pct = st.number_input(
            "Illustrative non-permissible income component (%)",
            min_value=0.0, max_value=100.0, value=1.0, step=0.1
        )
        st.caption("Enter a hypothetical percentage only; this is not a real company screening result.")
    with col2:
        purification_amount = investment_amount * non_permissible_income_pct / 100
        st.metric("Illustrative purification amount", f"PKR {purification_amount:,.2f}")

    st.subheader("Sample screening checklist")
    screening_df = pd.DataFrame(
        {
            "Screening area": [
                "Business activities",
                "Interest-bearing debt ratio",
                "Non-permissible interest income",
                "Independent Shariah review",
            ],
            "Prototype display": [
                "Review prohibited sectors",
                "Reference point in Assignment 3: approximately 30–33%",
                "Reference point in Assignment 3: below 5% of revenue",
                "Required before any real product launch",
            ],
            "Status": ["Illustrative", "Not verified", "Not verified", "Human oversight required"],
        }
    )
    st.dataframe(screening_df, use_container_width=True, hide_index=True)

    st.warning(
        "Purification is only an estimate in this prototype. Actual calculations require "
        "verified company data and the approved methodology of qualified Shariah scholars."
    )

st.sidebar.title("About Amanah Invest")
st.sidebar.write("A proposed Pakistan-focused Shariah-conscious robo-advisory platform.")
st.sidebar.markdown("**Core model:** Robo-advisory and wealth technology")
st.sidebar.markdown("**Main features:** Risk assessment • Portfolio allocation • Growth projection • Fee simulation")
st.sidebar.caption("Assignment 4 | Financial Innovation and Technology")
