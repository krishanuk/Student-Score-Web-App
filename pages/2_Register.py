import re
import streamlit as st
from auth import register_user

st.title("Register")

full_name = st.text_input("Full Name")
email = st.text_input("Email")
password = st.text_input("Password", type="password")
password2 = st.text_input("Confirm Password", type="password")

def is_valid_email(x: str) -> bool:
    return bool(re.match(r"^[^@\s]+@[^@\s]+\.[^@\s]+$", x.strip()))

if st.button("Create Account"):
    full_name = full_name.strip()
    email = email.strip().lower()

    errors = []
    if not full_name:
        errors.append("Full name is required.")
    if not email or not is_valid_email(email):
        errors.append("A valid email is required.")
    if not password or len(password) < 6:
        errors.append("Password must be at least 6 characters.")
    if password != password2:
        errors.append("Passwords do not match.")

    if errors:
        for e in errors:
            st.error(e)
        st.stop()

    ok, msg = register_user(full_name, email, password)
    if ok:
        st.success(msg)
    else:
        st.error(msg)
