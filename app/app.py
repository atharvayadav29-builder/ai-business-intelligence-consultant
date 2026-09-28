import streamlit as st

# ---------------------------------------------------------
# PAGE CONFIGURATION
# ---------------------------------------------------------

st.set_page_config(
    page_title="AI Business Intelligence Consultant",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ---------------------------------------------------------
# CUSTOM STYLING
# ---------------------------------------------------------

st.markdown(
    """
    <style>
        .stApp {
            background-color: #0b0d0f;
            color: #f5f5f5;
        }

        [data-testid="stSidebar"] {
            background-color: #111417;
            border-right: 1px solid #262a2e;
        }

        [data-testid="stSidebar"] * {
            color: #d9dde1;
        }

        .hero {
            padding: 35px 0 25px 0;
            border-bottom: 1px solid #2a2e32;
            margin-bottom: 28px;
        }

        .eyebrow {
            color: #8e969e;
            font-size: 13px;
            letter-spacing: 2px;
            text-transform: uppercase;
            margin-bottom: 12px;
        }

        .hero-title {
            font-size: 48px;
            line-height: 1.05;
            font-weight: 600;
            letter-spacing: -1.5px;
            margin: 0;
            color: #ffffff;
        }

        .hero-text {
            color: #9da5ad;
            font-size: 16px;
            max-width: 720px;
            margin-top: 15px;
            line-height: 1.6;
        }

        .section-title {
            font-size: 22px;
            font-weight: 600;
            color: #ffffff;
            margin: 30px 0 15px 0;
        }

        .kpi-card {
            background: #15191d;
            border: 1px solid #292e33;
            border-radius: 8px;
            padding: 20px;
            min-height: 125px;
        }

        .kpi-label {
            color: #8e969e;
            font-size: 13px;
            text-transform: uppercase;
            letter-spacing: 1px;
        }

        .kpi-value {
            color: #ffffff;
            font-size: 30px;
            font-weight: 600;
            margin-top: 8px;
        }

        .kpi-change {
            color: #78b894;
            font-size: 13px;
            margin-top: 6px;
        }

        .insight-card {
            background: #15191d;
            border: 1px solid #292e33;
            border-radius: 8px;
            padding: 22px;
            min-height: 180px;
        }

        .insight-label {
            color: #8e969e;
            font-size: 12px;
            text-transform: uppercase;
            letter-spacing: 1.5px;
            margin-bottom: 12px;
        }

        .insight-title {
            color: #ffffff;
            font-size: 18px;
            font-weight: 600;
            margin-bottom: 10px;
        }

        .insight-text {
            color: #aeb5bc;
            font-size: 14px;
            line-height: 1.6;
        }

        .recommendation {
            background: #171b1f;
            border-left: 3px solid #d5d9dd;
            padding: 18px 20px;
            margin-bottom: 12px;
            border-radius: 4px;
        }

        .recommendation-title {
            color: #ffffff;
            font-weight: 600;
            margin-bottom: 6px;
        }

        .recommendation-text {
            color: #aeb5bc;
            font-size: 14px;
            line-height: 1.5;
        }

        .footer {
            color: #656d75;
            font-size: 12px;
            margin-top: 50px;
            padding-top: 20px;
            border-top: 1px solid #24282c;
        }

        div[data-testid="stMetric"] {
            background-color: #15191d;
            border: 1px solid #292e33;
            padding: 15px;
            border-radius: 8px;
        }
    </style>
    """,
    unsafe_allow_html=True,
)

# ---------------------------------------------------------
# SIDEBAR
# ---------------------------------------------------------

with st.sidebar:
    st.markdown("### AI BUSINESS INTELLIGENCE")
    st.caption("Decision Intelligence Platform")

    st.divider()

    page = st.radio(
        "Navigate",
        [
            "Executive Command Center",
            "Business Diagnosis",
            "AI Consultant",
            "Forecasting",
            "Scenario Simulator",
        ],
    )

    st.divider()

    st.caption("DATA STATUS")
    st.success("Demo environment")

    st.caption("MODEL STATUS")
    st.info("Analytics engine online")

# ---------------------------------------------------------
# EXECUTIVE COMMAND CENTER
# ---------------------------------------------------------

if page == "Executive Command Center":

    st.markdown(
        """
        <div class="hero">
            <div class="eyebrow">AI Business Intelligence Consultant</div>
            <div class="hero-title">Turn business data into decisions.</div>
            <div class="hero-text">
                An executive decision-intelligence platform that diagnoses
                performance, identifies opportunities, forecasts outcomes,
                and translates analysis into actionable recommendations.
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.markdown(
        '<div class="section-title">Executive Overview</div>',
        unsafe_allow_html=True,
    )

    # KPI ROW
    kpi1, kpi2, kpi3, kpi4 = st.columns(4)

    with kpi1:
        st.markdown(
            """
            <div class="kpi-card">
                <div class="kpi-label">Revenue</div>
                <div class="kpi-value">$1.84M</div>
                <div class="kpi-change">↑ 8.4% vs prior period</div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    with kpi2:
        st.markdown(
            """
            <div class="kpi-card">
                <div class="kpi-label">Orders</div>
                <div class="kpi-value">42,681</div>
                <div class="kpi-change">↑ 5.7% vs prior period</div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    with kpi3:
        st.markdown(
            """
            <div class="kpi-card">
                <div class="kpi-label">Average Order Value</div>
                <div class="kpi-value">$43.12</div>
                <div class="kpi-change">↑ 2.6% vs prior period</div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    with kpi4:
        st.markdown(
            """
            <div class="kpi-card">
                <div class="kpi-label">Operational Risk</div>
                <div class="kpi-value">Medium</div>
                <div class="kpi-change">3 areas require attention</div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    # BUSINESS INTELLIGENCE
    st.markdown(
        '<div class="section-title">What is happening?</div>',
        unsafe_allow_html=True,
    )

    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown(
            """
            <div class="insight-card">
                <div class="insight-label">Performance Signal</div>
                <div class="insight-title">Revenue is expanding</div>
                <div class="insight-text">
                    Revenue growth is being driven primarily by higher order
                    volume rather than a major increase in average order value.
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    with col2:
        st.markdown(
            """
            <div class="insight-card">
                <div class="insight-label">Emerging Risk</div>
                <div class="insight-title">Delivery performance</div>
                <div class="insight-text">
                    A subset of regions is showing longer delivery times,
                    creating a potential customer-experience and retention risk.
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    with col3:
        st.markdown(
            """
            <div class="insight-card">
                <div class="insight-label">Opportunity</div>
                <div class="insight-title">Category concentration</div>
                <div class="insight-text">
                    Several high-performing categories show room for deeper
                    customer penetration and cross-category expansion.
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    # RECOMMENDATIONS
    st.markdown(
        '<div class="section-title">Management Recommendations</div>',
        unsafe_allow_html=True,
    )

    st.markdown(
        """
        <div class="recommendation">
            <div class="recommendation-title">
                01 — Investigate regional delivery bottlenecks
            </div>
            <div class="recommendation-text">
                Prioritize regions where delivery delays are materially above
                the network average and quantify their effect on customer
                experience.
            </div>
        </div>

        <div class="recommendation">
            <div class="recommendation-title">
                02 — Increase penetration of high-value categories
            </div>
            <div class="recommendation-text">
                Identify customers purchasing from one high-performing
                category who have not yet purchased from adjacent categories.
            </div>
        </div>

        <div class="recommendation">
            <div class="recommendation-title">
                03 — Monitor order-volume dependency
            </div>
            <div class="recommendation-text">
                Revenue growth is currently more dependent on order volume than
                basket expansion. Monitor whether this relationship persists.
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.markdown(
        """
        <div class="footer">
            AI Business Intelligence Consultant · Executive Decision Intelligence Prototype
        </div>
        """,
        unsafe_allow_html=True,
    )

# ---------------------------------------------------------
# OTHER PAGES — PLACEHOLDERS FOR NEXT DEVELOPMENT PHASE
# ---------------------------------------------------------

elif page == "Business Diagnosis":
    st.title("Business Diagnosis")
    st.write("Diagnostic engine will be connected to the business dataset next.")

elif page == "AI Consultant":
    st.title("AI Consultant")
    st.write("Natural-language business analysis will be added here.")

elif page == "Forecasting":
    st.title("Forecasting")
    st.write("Forecasting models will be added here.")

elif page == "Scenario Simulator":
    st.title("Scenario Simulator")
    st.write("Business scenario modelling will be added here.")