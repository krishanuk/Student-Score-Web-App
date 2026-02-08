import streamlit as st
from db import fetch_all

def require_login():
    if not st.session_state.get("user"):
        st.warning("Please login to access this page.")
        st.stop()

require_login()
st.title("My Predictions")

uid = st.session_state.user["id"]
rows = fetch_all("""
    SELECT predicted_score, age, study_hours, class_attendance, sleep_hours, created_at
    FROM predictions
    WHERE user_id=%s
    ORDER BY created_at DESC
    LIMIT 50
""", (uid,))

if not rows:
    st.info("No predictions saved yet.")
else:
    st.dataframe(rows, use_container_width=True)
