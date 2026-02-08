import streamlit as st

st.set_page_config(page_title="Student Score App", page_icon="🎓", layout="centered")

# Session init
if "user" not in st.session_state:
    st.session_state.user = None

# --- Light, clean UI styles (no dark theme) ---
st.markdown("""
<style>
  .block-container { max-width: 980px; padding-top: 2.0rem; padding-bottom: 2.5rem; }
  .hero {
    background: linear-gradient(135deg, rgba(37,99,235,0.10), rgba(124,58,237,0.08));
    border: 1px solid rgba(148,163,184,0.35);
    border-radius: 18px;
    padding: 1.3rem 1.4rem;
    box-shadow: 0 10px 26px rgba(0,0,0,0.06);
  }
  .hero h1 { margin: 0 0 0.25rem 0; font-size: 1.65rem; }
  .sub { color: rgba(15,23,42,0.70); margin: 0; }
  .chips { margin-top: 0.85rem; display: flex; gap: 0.5rem; flex-wrap: wrap; }
  .chip {
    display: inline-flex; align-items: center;
    padding: 0.28rem 0.55rem;
    border-radius: 999px;
    border: 1px solid rgba(148,163,184,0.35);
    background: rgba(255,255,255,0.85);
    font-size: 0.85rem;
    color: rgba(15,23,42,0.80);
  }
  .card {
    background: #ffffff;
    border: 1px solid rgba(148,163,184,0.35);
    border-radius: 18px;
    padding: 1.1rem 1.2rem;
    box-shadow: 0 10px 26px rgba(0,0,0,0.05);
  }
  .muted { color: rgba(15,23,42,0.70); }
</style>
""", unsafe_allow_html=True)

# --- Header / Hero ---
st.markdown("""
<div class="hero">
  <h1>🎓 Student Score Prediction System</h1>
  <p class="sub">A simple web application to predict <b>exam_score</b> using a trained ANN regression model.</p>
  <div class="chips">
    <span class="chip">ANN Regression</span>
    <span class="chip">RMSE (Kaggle)</span>
    <span class="chip">Login Required</span>
    
  </div>
</div>
""", unsafe_allow_html=True)

st.write("")

# --- Main content card ---
st.markdown('<div class="card">', unsafe_allow_html=True)

if st.session_state.user:
    st.success(f"Logged in as: {st.session_state.user.get('full_name', 'User')} ({st.session_state.user.get('email','')})")
    st.markdown("""
    **Next steps**
    1. Open **Predict** to submit student details and generate a score  
    2. Open **My Predictions** to view saved results
    """)
else:
    st.info("You are not logged in yet.")
    st.markdown("""
    **Get started**
    1. Open **Register** to create an account  
    2. Open **Login** to access prediction features
    """)

st.markdown("</div>", unsafe_allow_html=True)

st.write("")

# --- Small footer note ---
st.caption("Tip: Use the left sidebar pages (Register / Login / Predict / My Predictions) to navigate.")
