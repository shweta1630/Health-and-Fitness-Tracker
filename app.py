<<<<<<< HEAD
import streamlit as st
import pandas as pd
import plotly.express as px
from datetime import date

st.set_page_config(page_title="Health Tracker", layout="wide")
st.title("🏃 Health & Fitness Dashboard")

# --- Sidebar: Log new data ---
with st.sidebar:
    st.header("Log Today's Metrics")
    log_date = st.date_input("Date", date.today())
    weight = st.number_input("Weight (kg)", min_value=30.0, max_value=200.0, step=0.1)
    steps = st.number_input("Steps", min_value=0, step=100)
    sleep_hours = st.slider("Sleep (hours)", 0.0, 12.0, 7.0, 0.5)
    water_liters = st.number_input("Water (liters)", min_value=0.0, max_value=10.0, step=0.25)
    
    if st.button("Save Entry"):
        # In production, save to a database
        st.success(f"Logged data for {log_date}")

# --- Sample data (replace with your actual data source) ---
@st.cache_data
def load_data():
    dates = pd.date_range(end=date.today(), periods=30)
    return pd.DataFrame({
        "date": dates,
        "weight": 75 + (pd.Series(range(30)) * -0.1).values + pd.Series(range(30)).apply(lambda x: x % 3 * 0.2).values,
        "steps": [6000 + i * 150 + (i % 5) * 500 for i in range(30)],
        "sleep": [6.5 + (i % 7) * 0.3 for i in range(30)],
        "calories": [1800 + i * 20 + (i % 4) * 100 for i in range(30)],
    })

df = load_data()

# --- Metrics row ---
col1, col2, col3, col4 = st.columns(4)
col1.metric("Current Weight", f"{df['weight'].iloc[-1]:.1f} kg", f"{df['weight'].iloc[-1] - df['weight'].iloc[-7]:.1f} kg")
col2.metric("Avg Steps (7d)", f"{df['steps'].tail(7).mean():,.0f}")
col3.metric("Avg Sleep (7d)", f"{df['sleep'].tail(7).mean():.1f} hrs")
col4.metric("Calories Today", f"{df['calories'].iloc[-1]:,}")

# --- Charts ---
st.subheader("📈 Trends")

tab1, tab2, tab3 = st.tabs(["Weight", "Activity", "Sleep"])

with tab1:
    fig = px.line(df, x="date", y="weight", markers=True)
    fig.update_layout(yaxis_title="Weight (kg)")
    st.plotly_chart(fig, use_container_width=True)

with tab2:
    fig = px.bar(df, x="date", y="steps", color="steps", color_continuous_scale="Greens")
    st.plotly_chart(fig, use_container_width=True)

with tab3:
    fig = px.area(df, x="date", y="sleep")
    fig.update_layout(yaxis_title="Hours")
    st.plotly_chart(fig, use_container_width=True)
=======
import streamlit as st
import pandas as pd
import plotly.express as px
from datetime import date

st.set_page_config(page_title="Health Tracker", layout="wide")
st.title("🏃 Health & Fitness Dashboard")

# --- Sidebar: Log new data ---
with st.sidebar:
    st.header("Log Today's Metrics")
    log_date = st.date_input("Date", date.today())
    weight = st.number_input("Weight (kg)", min_value=30.0, max_value=200.0, step=0.1)
    steps = st.number_input("Steps", min_value=0, step=100)
    sleep_hours = st.slider("Sleep (hours)", 0.0, 12.0, 7.0, 0.5)
    water_liters = st.number_input("Water (liters)", min_value=0.0, max_value=10.0, step=0.25)
    
    if st.button("Save Entry"):
        # In production, save to a database
        st.success(f"Logged data for {log_date}")

# --- Sample data (replace with your actual data source) ---
@st.cache_data
def load_data():
    dates = pd.date_range(end=date.today(), periods=30)
    return pd.DataFrame({
        "date": dates,
        "weight": 75 + (pd.Series(range(30)) * -0.1).values + pd.Series(range(30)).apply(lambda x: x % 3 * 0.2).values,
        "steps": [6000 + i * 150 + (i % 5) * 500 for i in range(30)],
        "sleep": [6.5 + (i % 7) * 0.3 for i in range(30)],
        "calories": [1800 + i * 20 + (i % 4) * 100 for i in range(30)],
    })

df = load_data()

# --- Metrics row ---
col1, col2, col3, col4 = st.columns(4)
col1.metric("Current Weight", f"{df['weight'].iloc[-1]:.1f} kg", f"{df['weight'].iloc[-1] - df['weight'].iloc[-7]:.1f} kg")
col2.metric("Avg Steps (7d)", f"{df['steps'].tail(7).mean():,.0f}")
col3.metric("Avg Sleep (7d)", f"{df['sleep'].tail(7).mean():.1f} hrs")
col4.metric("Calories Today", f"{df['calories'].iloc[-1]:,}")

# --- Charts ---
st.subheader("📈 Trends")

tab1, tab2, tab3 = st.tabs(["Weight", "Activity", "Sleep"])

with tab1:
    fig = px.line(df, x="date", y="weight", markers=True)
    fig.update_layout(yaxis_title="Weight (kg)")
    st.plotly_chart(fig, use_container_width=True)

with tab2:
    fig = px.bar(df, x="date", y="steps", color="steps", color_continuous_scale="Greens")
    st.plotly_chart(fig, use_container_width=True)

with tab3:
    fig = px.area(df, x="date", y="sleep")
    fig.update_layout(yaxis_title="Hours")
    st.plotly_chart(fig, use_container_width=True)
>>>>>>> 179319e9e151fb3302e25d8e9f86c2ded8c83870
