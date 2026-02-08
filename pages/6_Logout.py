import streamlit as st


st.title("Logout")
if st.button("Confirm Logout"):
    st.session_state.user = None
    st.success("Logged out.")
    st.rerun()
