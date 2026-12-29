import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

st.set_page_config(
    page_title="Marketing Intelligence",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.markdown("""
<style>

.stApp {
    background: linear-gradient(135deg, #050B1C, #0A1733, #101F42);
    color: #EAF4FF;
}

header[data-testid="stHeader"] {
    background: rgba(5, 11, 28, 0.8);
}

.stApp p, .stApp label {
    color: #C5D8F5;
}

h1, h2, h3 {
    color: #EAF4FF !important;
}

[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #061126, #10264C);
    border-right: 1px solid #168BFF;
}

[data-testid="stSidebar"] * {
    color: #EAF4FF !important;
}

.main-title {
    font-size: 40px;
    font-weight: 850;
    color: #55C8FF !important;
    text-shadow: 0 0 12px #168BFF;
}

.subtitle {
    color: #A9C9EE;
    font-size: 17px;
}

.hero {
    background: linear-gradient(120deg, #102B59, #0755A5, #09234A);
    padding: 45px;
    border-radius: 20px;
    border: 1px solid #32B8FF;
    box-shadow: 0 0 25px rgba(0,145,255,0.35);
    margin-bottom: 25px;
}

.hero h1 {
    color: white !important;
    font-size: 42px;
    text-shadow: 0 0 15px #39BFFF;
}

.hero p {
    color: #D8EEFF;
    font-size: 17px;
}

.section-title {
    color: #55C8FF;
    font-size: 25px;
    font-weight: 750;
    text-shadow: 0 0 8px #087EDB;
}

.info-card {
    background: linear-gradient(145deg, #10264A, #0B1B36);
    padding: 23px;
    border-radius: 16px;
    border: 1px solid #2466A8;
    box-shadow: 0 0 18px rgba(0,140,255,0.18);
    min-height: 145px;
}

.info-card h3 {
    color: #55C8FF !important;
}

.info-card p {
    color: #C5D8F5;
}

[data-testid="stMetric"] {
    background: linear-gradient(145deg, #10264A, #142F59);
    padding: 20px;
    border-radius: 15px;
    border: 1px solid #1976D2;
    box-shadow: 0 0 15px rgba(0,145,255,0.20);
}

[data-testid="stMetricLabel"] {
    color: #A9D8FF !important;
}

[data-testid="stMetricValue"] {
    color: #58C8FF !important;
    text-shadow: 0 0 10px #168BFF;
}

[data-testid="stDataFrame"] {
    border: 1px solid #1976D2;
    border-radius: 12px;
}

div.stButton > button,
div.stDownloadButton > button {
    background: linear-gradient(90deg, #0755A5, #087FCE);
    color: white;
    border: 1px solid #55C8FF;
    border-radius: 10px;
    font-weight: 700;
    box-shadow: 0 0 12px rgba(0,145,255,0.35);
}

div.stButton > button:hover,
div.stDownloadButton > button:hover {
    background: #139DFF;
    color: white;
    box-shadow: 0 0 22px #168BFF;
}

.stProgress > div > div > div {
    background: linear-gradient(90deg, #087FCE, #55C8FF);
}

.footer {
    text-align: center;
    color: #83B8E8;
    padding: 25px;
    font-size: 13px;
    border-top: 1px solid #174D82;
}

hr {
    border-color: #1B4778;
}

</style>
""", unsafe_allow_html=True)



DATA_FILE = Path(__file__).parent / "dataset.csv"

if not DATA_FILE.exists():
    st.error("dataset.csv file not found!")
    st.info("Keep app.py and dataset.csv in the same folder.")
    st.stop()

try:
    df = pd.read_csv(DATA_FILE)
    df.columns = df.columns.str.strip()

except Exception as e:
    st.error(f"Dataset loading error: {e}")
    st.stop()


required_columns = [
    "Channel",
    "Ad_Clicks",
    "Landing_Visits",
    "Signups",
    "Purchases"
]

if not all(col in df.columns for col in required_columns):
    st.error("Required dataset columns are missing.")
    st.write("Required columns:", required_columns)
    st.write("Available columns:", df.columns.tolist())
    st.stop()

if df.empty:
    st.error("Dataset is empty.")
    st.stop()

for col in required_columns[1:]:
    df[col] = pd.to_numeric(df[col], errors="coerce")

if df[required_columns[1:]].isnull().any().any():
    st.error("Dataset contains missing or invalid numeric values.")
    st.stop()

if (df[required_columns[1:]] < 0).any().any():
    st.error("Negative values are not allowed.")
    st.stop()


def percentage(a, b):
    if b == 0:
        return 0
    return (a / b) * 100


total_clicks = int(df["Ad_Clicks"].sum())
total_visits = int(df["Landing_Visits"].sum())
total_signups = int(df["Signups"].sum())
total_purchases = int(df["Purchases"].sum())

overall_conversion = percentage(
    total_purchases, total_clicks
)

signup_rate = percentage(
    total_signups, total_visits
)

purchase_rate = percentage(
    total_purchases, total_signups
)


st.sidebar.markdown("""
<div style="text-align:center;padding:20px 0;">
    <h1 style="font-size:28px;color:#55C8FF;">
        ◈ MARKETING
    </h1>
    <h3 style="color:#55C8FF;">
        INTELLIGENCE
    </h3>
    <p style="font-size:12px;">
        BUSINESS ANALYTICS PLATFORM
    </p>
</div>
""", unsafe_allow_html=True)

st.sidebar.markdown("---")
st.sidebar.markdown("### MAIN MENU")

page = st.sidebar.radio(
    "Navigation",
    [
        "Welcome",
        "Home Dashboard",
        "Funnel Analysis",
        "Channel Performance",
        "Reports",
        "Business Insights",
        "About Project"
    ],
    label_visibility="collapsed"
)

st.sidebar.markdown("---")
st.sidebar.success("Analytics System Active")

st.sidebar.markdown("""
<div style="padding-top:20px;font-size:12px;">
Powered by Python<br>
Pandas | Matplotlib | Streamlit
</div>
""", unsafe_allow_html=True)




if page == "Welcome":

    st.markdown("""
    <div class="hero">
        <p>✦ WELCOME TO YOUR ANALYTICS WORKSPACE</p>
        <h1>MARKETING<br>INTELLIGENCE</h1>
        <h3>Transform Marketing Data into Business Growth.</h3>
        <p>
        Analyze customer journeys, monitor marketing performance
        and discover meaningful business insights.
        </p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown(
        '<h2 class="section-title">Explore Your Workspace</h2>',
        unsafe_allow_html=True
    )

    c1, c2, c3 = st.columns(3)

    with c1:
        st.markdown("""
        <div class="info-card">
        <h3>📊 Funnel Analysis</h3>
        <p>Track customers through every conversion stage.</p>
        </div>
        """, unsafe_allow_html=True)

    with c2:
        st.markdown("""
        <div class="info-card">
        <h3>📈 Channel Analysis</h3>
        <p>Compare marketing channel performance.</p>
        </div>
        """, unsafe_allow_html=True)

    with c3:
        st.markdown("""
        <div class="info-card">
        <h3>💡 Smart Insights</h3>
        <p>Discover business opportunities.</p>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("---")
    st.markdown("### PROJECT OVERVIEW")

    a, b, c = st.columns(3)

    a.metric("Marketing Channels", df["Channel"].nunique())
    b.metric("Total Ad Clicks", f"{total_clicks:,}")
    c.metric("Total Purchases", f"{total_purchases:,}")



elif page == "Home Dashboard":

    st.markdown(
        '<h1 class="main-title">Executive Dashboard</h1>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<p class="subtitle">Marketing performance at a glance.</p>',
        unsafe_allow_html=True
    )

    st.markdown("### KEY PERFORMANCE INDICATORS")

    c1, c2, c3, c4 = st.columns(4)

    c1.metric("Ad Clicks", f"{total_clicks:,}")
    c2.metric("Landing Visits", f"{total_visits:,}")
    c3.metric("Signups", f"{total_signups:,}")
    c4.metric("Purchases", f"{total_purchases:,}")

    st.markdown("---")
    st.markdown("### CONVERSION OVERVIEW")

    c1, c2, c3 = st.columns(3)

    c1.metric("Overall Conversion", f"{overall_conversion:.2f}%")
    c2.metric("Signup Rate", f"{signup_rate:.2f}%")
    c3.metric("Purchase Rate", f"{purchase_rate:.2f}%")

    st.markdown("### MARKETING CHANNEL DATA")

    st.dataframe(
        df,
        use_container_width=True,
        hide_index=True
    )

    st.markdown("### CUSTOMER PURCHASES BY CHANNEL")

    fig, ax = plt.subplots(figsize=(10, 4))

    ax.bar(
        df["Channel"],
        df["Purchases"],
        color="#20BFFF",
        width=0.55
    )

    ax.set_ylabel("Number of Purchases", color="#55C8FF")
    ax.set_title("Channel Purchase Comparison", color="#55C8FF")
    ax.set_facecolor("#10264A")
    fig.patch.set_facecolor("#0A1733")

    ax.tick_params(colors="#C5D8F5")
    ax.spines["bottom"].set_color("#55C8FF")
    ax.spines["left"].set_color("#55C8FF")
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)

    st.pyplot(fig)
    plt.close(fig)



elif page == "Funnel Analysis":

    st.markdown(
        '<h1 class="main-title">Marketing Funnel Analysis</h1>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<p class="subtitle">Understand customer conversion at every stage.</p>',
        unsafe_allow_html=True
    )

    funnel = {
        "Ad Clicks": total_clicks,
        "Landing Visits": total_visits,
        "Signups": total_signups,
        "Purchases": total_purchases
    }

    fig, ax = plt.subplots(figsize=(10, 5))

    ax.bar(
        list(funnel.keys()),
        list(funnel.values()),
        color=["#168BFF", "#20BFFF", "#3975E8", "#54D8FF"],
        width=0.55
    )

    ax.set_title("Customer Conversion Funnel", color="#55C8FF")
    ax.set_ylabel("Number of Users", color="#55C8FF")
    ax.set_facecolor("#10264A")
    fig.patch.set_facecolor("#0A1733")
    ax.tick_params(colors="#C5D8F5")
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)

    st.pyplot(fig)
    plt.close(fig)

    st.markdown("### CONVERSION DETAILS")

    stages = list(funnel.values())
    names = list(funnel.keys())

    for i in range(len(stages) - 1):

        rate = percentage(stages[i + 1], stages[i])
        drop = 100 - rate

        st.write(f"*{names[i]} → {names[i+1]}*")
        st.write(f"Conversion Rate: {rate:.2f}%")
        st.write(f"Drop-off Rate: {drop:.2f}%")

        st.progress(min(rate / 100, 1.0))




elif page == "Channel Performance":

    st.markdown(
        '<h1 class="main-title">Channel Performance</h1>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<p class="subtitle">Compare different marketing channels.</p>',
        unsafe_allow_html=True
    )

    selected_channels = st.multiselect(
        "Select Marketing Channels",
        df["Channel"].unique().tolist(),
        default=df["Channel"].unique().tolist()
    )

    filtered = df[df["Channel"].isin(selected_channels)]

    if filtered.empty:
        st.warning("Select at least one channel.")

    else:

        st.markdown("### CHANNEL COMPARISON")

        chart_data = filtered.set_index("Channel")[
            ["Ad_Clicks", "Landing_Visits", "Signups", "Purchases"]
        ]

        st.bar_chart(chart_data, color=["#20BFFF", "#3975E8", "#54D8FF", "#168BFF"])

        result = filtered.copy()

        result["Conversion Rate (%)"] = result.apply(
            lambda row: percentage(
                row["Purchases"], row["Ad_Clicks"]
            ),
            axis=1
        )

        st.markdown("### CHANNEL CONVERSION RATES")

        st.dataframe(
            result[["Channel", "Conversion Rate (%)"]],
            use_container_width=True,
            hide_index=True
        )

        best = result.loc[
            result["Conversion Rate (%)"].idxmax()
        ]

        st.success(
            f"Best conversion channel: {best['Channel']} "
            f"({best['Conversion Rate (%)']:.2f}%)"
        )



elif page == "Reports":

    st.markdown(
        '<h1 class="main-title">Marketing Reports</h1>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<p class="subtitle">View and download marketing reports.</p>',
        unsafe_allow_html=True
    )

    report = df.copy()

    report["Conversion Rate (%)"] = report.apply(
        lambda row: percentage(
            row["Purchases"], row["Ad_Clicks"]
        ),
        axis=1
    )

    report["Signup Rate (%)"] = report.apply(
        lambda row: percentage(
            row["Signups"], row["Landing_Visits"]
        ),
        axis=1
    )

    st.markdown("### COMPLETE MARKETING REPORT")

    st.dataframe(
        report,
        use_container_width=True,
        hide_index=True
    )

    csv_data = report.to_csv(index=False).encode("utf-8")

    st.download_button(
        label="⬇️ Download Marketing Report",
        data=csv_data,
        file_name="marketing_report.csv",
        mime="text/csv"
    )

    st.markdown("---")
    st.markdown("### SUMMARY")

    st.write(f"Total Marketing Channels: {len(df)}")
    st.write(f"Total Ad Clicks: {total_clicks:,}")
    st.write(f"Total Purchases: {total_purchases:,}")
    st.write(f"Overall Conversion: {overall_conversion:.2f}%")

elif page == "Business Insights":

    st.markdown(
        '<h1 class="main-title">Business Insights</h1>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<p class="subtitle">Discover findings from marketing data.</p>',
        unsafe_allow_html=True
    )

    result = df.copy()

    result["Conversion Rate (%)"] = result.apply(
        lambda row: percentage(
            row["Purchases"], row["Ad_Clicks"]
        ),
        axis=1
    )

    best_channel = result.loc[
        result["Conversion Rate (%)"].idxmax()
    ]

    st.success(
        f"🏆 Best performing channel: {best_channel['Channel']}"
    )

    stages = [
        ("Ad Clicks", total_clicks),
        ("Landing Visits", total_visits),
        ("Signups", total_signups),
        ("Purchases", total_purchases)
    ]

    drops = []

    for i in range(len(stages) - 1):

        rate = percentage(
            stages[i + 1][1],
            stages[i][1]
        )

        drops.append((
            stages[i][0] + " to " + stages[i + 1][0],
            100 - rate
        ))

    if drops:

        largest = max(drops, key=lambda x: x[1])

        st.warning(
            f"Largest drop-off: {largest[0]} "
            f"({largest[1]:.2f}%)"
        )

    st.markdown("### BUSINESS RECOMMENDATIONS")

    recommendations = [
        ("01. Improve Landing Pages",
         "Optimize landing pages to encourage more visitors to sign up."),

        ("02. Focus on Successful Channels",
         "Analyze high-performing channels and improve campaign strategies."),

        ("03. Improve Customer Conversion",
         "Understand customer drop-offs and improve the purchase journey.")
    ]

    for title, description in recommendations:

        st.markdown(
            f"""
            <div class="info-card">
                <h3>{title}</h3>
                <p>{description}</p>
            </div>
            """,
            unsafe_allow_html=True
        )

        st.write("")


elif page == "About Project":

    st.markdown(
        '<h1 class="main-title">About The Project</h1>',
        unsafe_allow_html=True
    )

    st.markdown("""
    <div class="hero">
        <h1>MARKETING INTELLIGENCE</h1>
        <p>Business Analytics Platform</p>
        <p>
        A data analytics project designed to analyze marketing
        performance, customer conversion and business growth.
        </p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("### TECHNOLOGIES USED")

    c1, c2, c3 = st.columns(3)

    with c1:
        st.markdown("""
        <div class="info-card">
        <h3>🐍 Python</h3>
        <p>Programming language for data analysis.</p>
        </div>
        """, unsafe_allow_html=True)

    with c2:
        st.markdown("""
        <div class="info-card">
        <h3>🐼 Pandas</h3>
        <p>Data processing and manipulation.</p>
        </div>
        """, unsafe_allow_html=True)

    with c3:
        st.markdown("""
        <div class="info-card">
        <h3>📊 Streamlit</h3>
        <p>Interactive analytics dashboard.</p>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("### PROJECT OBJECTIVES")

    st.write("1. Analyze marketing channel performance.")
    st.write("2. Calculate customer conversion rates.")
    st.write("3. Identify customer drop-off stages.")
    st.write("4. Generate business insights.")
    st.write("5. Present interactive visualizations.")



st.markdown("""
<div class="footer">
    MARKETING INTELLIGENCE | BUSINESS ANALYTICS PLATFORM
    <br>
    Designed with Python, Pandas, Matplotlib and Streamlit
</div>
""", unsafe_allow_html=True)