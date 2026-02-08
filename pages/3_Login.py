import streamlit as st
from auth import login_user

st.set_page_config(page_title="Login", page_icon="🔐", layout="centered")

st.title("🔐 Login")

email = st.text_input("Email")
password = st.text_input("Password", type="password")

if st.button("Login"):
    ok, user, msg = login_user(email.strip().lower(), password)

    if ok:
        st.session_state.user = user
        st.success("Login successful. Redirecting to prediction page...")
        st.switch_page("pages/4_Predict.py")   # ✅ redirect
    else:
        st.error(msg)
