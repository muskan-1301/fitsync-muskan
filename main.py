import streamlit as st
import pandas as pd
import plotly.express as px
from modules.processor import process_data

# ---------------- PAGE CONFIG ----------------
st.set_page_config(layout="wide", page_title="FitSync", page_icon="💪")

# ---------------- THEME ----------------
st.markdown("""
<style>
* { font-family: 'Inter', sans-serif; }
#MainMenu, footer, header { visibility: hidden; }

.stApp {
    background: #0a0f1c;
    color: #e5e7eb;
}

/* SIDEBAR */
section[data-testid="stSidebar"] {
    background: #020617;
    border-right: 1px solid rgba(56,189,248,0.1);
}

/* HEADER (UPGRADED) */
.header {
    text-align: center;
    margin-top: 30px;
    margin-bottom: 40px;
}

.title {
    font-size: 48px;
    font-weight: 800;
    background: linear-gradient(90deg, #38bdf8, #818cf8);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
}

.subtitle {
    color: #94a3b8;
    font-size: 16px;
    margin-top: 8px;
}

/* SECTION */
.section-title {
    font-size: 15px;
    font-weight: 600;
    margin: 25px 0 10px;
    color: #cbd5f5;
}

/* CARD (MATCH DASHBOARD/TRENDS) */
.card {
    background: rgba(17, 24, 39, 0.9);
    border-radius: 14px;
    border: 1px solid rgba(56,189,248,0.08);
    padding: 18px;
    position: relative;
    transition: 0.25s ease;
}

/* accent line */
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
</style>
""", unsafe_allow_html=True)

# ---------------- SIDEBAR ----------------
st.sidebar.markdown("### Filters")

time_range = st.sidebar.selectbox(
    "Time Range",
    ["Last 7 Days", "Last 30 Days", "All Time"]
)

# ---------------- DATA ----------------
df = process_data().sort_values(by='Date')

if time_range == "Last 7 Days":
    df = df.tail(7)
elif time_range == "Last 30 Days":
    df = df.tail(30)

latest = df.iloc[-1]

# ---------------- HEADER ----------------
status = "Good" if latest['Recovery_Score'] > 70 else "Needs Attention"

st.markdown(f"""
<div class="header">
    <div class="title">FitSync</div>
    <div class="subtitle">Your personal health analytics platform</div>
    <div style="margin-top:12px;color:#94a3b8;font-size:14px;">
        Status: {status}
    </div>
</div>
""", unsafe_allow_html=True)

# ---------------- TODAY ----------------
st.markdown('<div class="section-title">Today</div>', unsafe_allow_html=True)

c1, c2, c3 = st.columns(3)

def metric(label, value):
    return f"""
    <div class="card">
        <div class="metric-label">{label}</div>
        <div class="metric-value">{value}</div>
    </div>
    """

with c1:
    st.markdown(metric("Steps", int(latest['Steps'])), unsafe_allow_html=True)

with c2:
    st.markdown(metric("Sleep", f"{latest['Sleep_Hours']:.1f} hrs"), unsafe_allow_html=True)

with c3:
    st.markdown(metric("Recovery", f"{latest['Recovery_Score']:.1f}"), unsafe_allow_html=True)

# ---------------- WEEKLY TREND ----------------
st.markdown('<div class="section-title">Weekly Trend</div>', unsafe_allow_html=True)

recent = df.tail(7)

fig = px.line(
    recent,
    x='Date',
    y='Recovery_Score',
    color_discrete_sequence=["#38bdf8"]
)

fig.update_layout(
    template="plotly_dark",
    paper_bgcolor='rgba(0,0,0,0)',
    plot_bgcolor='rgba(0,0,0,0)'
)

st.plotly_chart(fig, use_container_width=True)

# ---------------- GOALS ----------------
st.markdown('<div class="section-title">Goals</div>', unsafe_allow_html=True)

goal_steps = min(latest['Steps'] / 10000, 1.0)
goal_sleep = min(latest['Sleep_Hours'] / 8, 1.0)

g1, g2 = st.columns(2)

with g1:
    st.progress(goal_steps)
    st.caption(f"Steps Goal: {int(goal_steps*100)}%")

with g2:
    st.progress(goal_sleep)
    st.caption(f"Sleep Goal: {int(goal_sleep*100)}%")

# ---------------- INSIGHTS ----------------
st.markdown('<div class="section-title">Insights</div>', unsafe_allow_html=True)

insights = []

if latest['Sleep_Hours'] < 6:
    insights.append("⚠️ Low sleep detected")

if latest['Steps'] < 5000:
    insights.append("🚶 Low activity")

if latest['Recovery_Score'] < 50:
    insights.append("⚡ Recovery is low")

if not insights:
    insights.append("✅ You're doing great")

for i in insights:
    st.markdown(f'<div class="card">{i}</div>', unsafe_allow_html=True)

# ---------------- FOOTER ----------------
st.markdown(
    "<div style='text-align:center;margin-top:20px;color:#64748b;'>FitSync • Home</div>",
    unsafe_allow_html=True
)