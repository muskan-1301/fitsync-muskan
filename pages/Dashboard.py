import pandas as pd
import plotly.express as px
import streamlit as st
from modules.processor import process_data

# ---------------- PAGE CONFIG ----------------
st.set_page_config(layout="wide", page_title="FitSync", page_icon="📊")

# ---------------- THEME ----------------
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap');

* { font-family: 'Inter', sans-serif; }
#MainMenu, footer, header { visibility: hidden; }

/* BASE */
.stApp {
    background: #0a0f1c;
    color: #e5e7eb;
}

/* CONTAINER */
.block-container {
    max-width: 1200px;
    padding-top: 2rem;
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

/* top accent line */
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

/* hover */
.card:hover {
    transform: translateY(-3px);
    border-color: rgba(99,102,241,0.4);
    box-shadow: 0 10px 25px rgba(99,102,241,0.15);
}

/* PRIMARY CARD */
.primary {
    border: 1px solid rgba(99,102,241,0.4);
}

/* METRIC */
.metric-label {
    font-size: 12px;
    color: #94a3b8;
}

.metric-value {
    font-size: 32px;
    font-weight: 700;
    margin-top: 6px;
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
    <div class="title">FitSync Analytics</div>
    <div class="subtitle">Monitor activity, recovery & performance</div>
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

# ---------------- METRICS ----------------
st.markdown('<div class="section-title">Overview</div>', unsafe_allow_html=True)

col1, col2, col3 = st.columns([1.2, 1, 1])

avg_steps = df["Steps"].mean()
avg_sleep = df["Sleep_Hours"].mean()
avg_recovery = df["Recovery_Score"].mean()

def metric(label, value, primary=False):
    cls = "card primary" if primary else "card"
    return f"""
    <div class="{cls}">
        <div class="metric-label">{label}</div>
        <div class="metric-value">{value}</div>
    </div>
    """

with col1:
    st.markdown(metric("Steps", int(avg_steps), True), unsafe_allow_html=True)

with col2:
    st.markdown(metric("Sleep", f"{avg_sleep:.1f} hrs"), unsafe_allow_html=True)

with col3:
    st.markdown(metric("Recovery", f"{avg_recovery:.1f}"), unsafe_allow_html=True)

# ---------------- CHART STYLE ----------------
def style(fig):
    fig.update_layout(
        template="plotly_dark",
        paper_bgcolor='rgba(0,0,0,0)',
        plot_bgcolor='rgba(0,0,0,0)',
        font=dict(color="#e5e7eb"),
        margin=dict(l=10, r=10, t=30, b=10)
    )
    fig.update_traces(line=dict(width=3), marker=dict(size=6))
    return fig

# ---------------- CHARTS ----------------
st.markdown('<div class="section-title">Insights</div>', unsafe_allow_html=True)

col1, col2 = st.columns(2)

with col1:
    st.markdown('<div class="chart-card">', unsafe_allow_html=True)
    fig1 = px.line(df, x='Date', y=['Recovery_Score', 'Sleep_Hours'],
                   color_discrete_sequence=["#38bdf8", "#818cf8"])
    st.plotly_chart(style(fig1), use_container_width=True)
    st.markdown('</div>', unsafe_allow_html=True)

with col2:
    st.markdown('<div class="chart-card">', unsafe_allow_html=True)
    fig2 = px.scatter(df, x='Steps', y='Recovery_Score',
                      color='Sleep_Hours',
                      color_continuous_scale='plasma')
    st.plotly_chart(style(fig2), use_container_width=True)
    st.markdown('</div>', unsafe_allow_html=True)

col3, col4 = st.columns(2)

with col3:
    st.markdown('<div class="chart-card">', unsafe_allow_html=True)
    fig3 = px.scatter(df, x='Heart_Rate_bpm', y='Recovery_Score',
                      color='Recovery_Score',
                      color_continuous_scale='viridis')
    st.plotly_chart(style(fig3), use_container_width=True)
    st.markdown('</div>', unsafe_allow_html=True)

with col4:
    st.markdown('<div class="chart-card">', unsafe_allow_html=True)
    fig4 = px.line(df, x='Date', y='Calories_Burned',
                   color_discrete_sequence=["#22c55e"])
    st.plotly_chart(style(fig4), use_container_width=True)
    st.markdown('</div>', unsafe_allow_html=True)

# ---------------- FOOTER ----------------
st.markdown(
    "<div style='text-align:center; margin-top:25px; color:#64748b;'>FitSync • Premium Dashboard</div>",
    unsafe_allow_html=True
)