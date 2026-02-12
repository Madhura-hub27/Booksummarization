import streamlit as st
import requests
import pandas as pd
import matplotlib.pyplot as plt

API_BASE = "http://127.0.0.1:8000"

st.set_page_config(page_title="Admin Dashboard", layout="wide")
st.title("🛠️ Admin Dashboard")

# ---------------- SYSTEM STATS ----------------
st.subheader("📊 System Statistics")

stats = requests.get(f"{API_BASE}/admin/stats").json()

col1, col2, col3 = st.columns(3)
col1.metric("Total Users", stats["total_users"])
col2.metric("Total Books", stats["total_books"])
col3.metric("Total Summaries", stats["total_summaries"])

# ---------------- USERS TABLE ----------------
st.markdown("---")
st.subheader("👥 User Management")

users = requests.get(f"{API_BASE}/admin/users").json()
df = pd.DataFrame(users)
st.dataframe(df)

for user in users:
    if user["active"]:
        if st.button(f"Deactivate {user['email']}", key=user["id"]):
            requests.post(f"{API_BASE}/admin/users/{user['id']}/deactivate")
            st.experimental_rerun()

# ---------------- BASIC ANALYTICS ----------------
st.markdown("---")
st.subheader("📈 Usage Analytics")

data = {
    "Metric": ["Users", "Books", "Summaries"],
    "Count": [
        stats["total_users"],
        stats["total_books"],
        stats["total_summaries"]
    ]
}

df_chart = pd.DataFrame(data)

fig, ax = plt.subplots()
ax.bar(df_chart["Metric"], df_chart["Count"])
st.pyplot(fig)

st.markdown("---")
st.subheader("🩺 System Health")

st.success("API Status: Running")
st.info("Database: In-Memory (Development Mode)")
st.warning("Model Latency: Normal")
