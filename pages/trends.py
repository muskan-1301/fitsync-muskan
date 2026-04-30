import streamlit as st
import pandas as pd
import plotly.express as px
from modules.processor import process_data

# ---------------- PAGE CONFIG ----------------
st.set_page_config(layout="wide", page_title="Trends", page_icon="📈")

# ---------------- THEME ----------------
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap');

* { font-family: 'Inter', sans-serif; }
#MainMenu, footer, header { visibility: hidden; }

.stApp {
    background: #0a0f1c;
    color: #e5e7eb;
}

/* HEADER */
.header {
    margin-bottom: 25px;
}

.title {
    font-size: 28px;
    font-weight: 700;
    background: linear-gradient(90deg, #38bdf8, #818cf8);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
}

.subtitle {
    color: #94a3b8;
    margin-top: 4px;
    font-size: 14px;
}

/* SECTION */
.section-title {
    font-size: 14px;
    font-weight: 600;
    color: #cbd5f5;
    margin: 25px 0 10px;
}

/* CARD */
.card {
    background: rgba(17, 24, 39, 0.9);
    border-radius: 14px;
    border: 1px solid rgba(56,189,248,0.08);
    padding: 18px;
    position: relative;
    transition: 0.25s ease;
}

.card::before {
    content: '';
    position: absolute;
    top: 0;
    left: 0;
    height: 3px;
    width: 100%;
    border-radius: 14px 14px 0 0;
    background: linear-gradient(90deg, #38bdf8, #818cf8);
    opacity: 0.6;
}

.card:hover {
    transform: translateY(-3px);
    border-color: rgba(99,102,241,0.4);
    box-shadow: 0 10px 25px rgba(99,102,241,0.15);
}

/* CHART CARD */
.chart-card {
    background: rgba(17,24,39,0.95);
    border-radius: 14px;
    border: 1px solid rgba(56,189,248,0.08);
    padding: 15px;
}

/* SIDEBAR */
section[data-testid="stSidebar"] {
    background: #020617;
    border-right: 1px solid rgba(56,189,248,0.1);
}
</style>
""", unsafe_allow_html=True)

# ---------------- HEADER ----------------
st.markdown("""
<div class="header">
    <div class="title">Trends & Insights</div>
    <div class="subtitle">Deep dive into patterns and distributions</div>
</div>
""", unsafe_allow_html=True)

# ---------------- DATA ----------------
@st.cache_data
def load_data():
    return process_data()

df = load_data()

# ---------------- SIDEBAR ----------------
st.sidebar.markdown("### Filters")

time_range = st.sidebar.selectbox(
    "Time Range",
    ["Last 7 Days", "Last 30 Days", "All Time"]
)

df = df.sort_values(by='Date')

if time_range == "Last 7 Days":
    df = df.tail(7)
elif time_range == "Last 30 Days":
    df = df.tail(30)

# ---------------- SUMMARY ----------------
st.markdown('<div class="section-title">Summary</div>', unsafe_allow_html=True)

col1, col2, col3, col4 = st.columns(4)

def stat(label, value):
    return f"""
    <div class="card">
        <div style="font-size:12px;color:#94a3b8;">{label}</div>
        <div style="font-size:24px;font-weight:600;margin-top:6px;">{value}</div>
    </div>
    """

with col1:
    st.markdown(stat("Avg Recovery", f"{df['Recovery_Score'].mean():.1f}"), unsafe_allow_html=True)

with col2:
    st.markdown(stat("Avg Sleep", f"{df['Sleep_Hours'].mean():.1f} hrs"), unsafe_allow_html=True)

with col3:
    st.markdown(stat("Avg Steps", int(df['Steps'].mean())), unsafe_allow_html=True)

with col4:
    st.markdown(stat("Avg Calories", int(df['Calories_Burned'].mean())), unsafe_allow_html=True)

# ---------------- STYLE FUNCTION ----------------
def style(fig, is_hist=False):
    fig.update_layout(
        template="plotly_dark",
        paper_bgcolor='rgba(0,0,0,0)',
        plot_bgcolor='rgba(0,0,0,0)',
        font=dict(color="#e5e7eb"),
        margin=dict(l=10, r=10, t=30, b=10)
    )

    if not is_hist:
        fig.update_traces(line=dict(width=3), marker=dict(size=6))
    else:
        fig.update_traces(marker=dict(opacity=0.8))

    return fig

# ---------------- MONTHLY TREND ----------------
st.markdown('<div class="section-title">Monthly Recovery Trend</div>', unsafe_allow_html=True)

df['Month'] = pd.to_datetime(df['Date']).dt.to_period('M')
monthly = df.groupby('Month')['Recovery_Score'].mean().reset_index()
monthly['Month'] = monthly['Month'].astype(str)

st.markdown('<div class="chart-card">', unsafe_allow_html=True)
fig1 = px.line(monthly, x='Month', y='Recovery_Score',
               color_discrete_sequence=["#38bdf8"])
st.plotly_chart(style(fig1), use_container_width=True)
st.markdown('</div>', unsafe_allow_html=True)

# ---------------- DISTRIBUTIONS ----------------
st.markdown('<div class="section-title">Distributions</div>', unsafe_allow_html=True)

col1, col2 = st.columns(2)

def hist(col, color):
    fig = px.histogram(
        df,
        x=col,
        nbins=20,
        color_discrete_sequence=[color]
    )
    return style(fig, is_hist=True)

with col1:
    st.markdown('<div class="chart-card">', unsafe_allow_html=True)
    st.markdown("### Steps Distribution")
    st.plotly_chart(hist('Steps', "#38bdf8"), use_container_width=True)
    st.markdown('</div>', unsafe_allow_html=True)

    st.markdown('<div class="chart-card">', unsafe_allow_html=True)
    st.markdown("### Recovery Distribution")
    st.plotly_chart(hist('Recovery_Score', "#818cf8"), use_container_width=True)
    st.markdown('</div>', unsafe_allow_html=True)

with col2:
    st.markdown('<div class="chart-card">', unsafe_allow_html=True)
    st.markdown("### Sleep Distribution")
    st.plotly_chart(hist('Sleep_Hours', "#a855f7"), use_container_width=True)
    st.markdown('</div>', unsafe_allow_html=True)

    st.markdown('<div class="chart-card">', unsafe_allow_html=True)
    st.markdown("### Calories Distribution")
    st.plotly_chart(hist('Calories_Burned', "#22c55e"), use_container_width=True)
    st.markdown('</div>', unsafe_allow_html=True)

# ---------------- FOOTER ----------------
st.markdown(
    "<div style='text-align:center;margin-top:25px;color:#64748b;'>FitSync • Trends</div>",
    unsafe_allow_html=True
)