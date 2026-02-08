import streamlit as st
from model_service import load_artifacts, predict_score
from db import execute

def require_login():
    if not st.session_state.get("user"):
        st.warning("Please login to access this page.")
        st.stop()

require_login()
st.title("Predict Exam Score")

@st.cache_resource
def artifacts():
    return load_artifacts()

model, scaler, feature_columns = artifacts()

col1, col2 = st.columns(2)

with col1:
    age = st.number_input("Age", min_value=17, max_value=24, value=21, step=1)
    study_hours = st.number_input("Study Hours", min_value=0.0, max_value=8.0, value=4.0, step=0.1)
    class_attendance = st.number_input("Class Attendance (%)", min_value=40.0, max_value=100.0, value=72.0, step=0.1)
    sleep_hours = st.number_input("Sleep Hours", min_value=4.0, max_value=10.0, value=7.1, step=0.1)

with col2:
    gender = st.selectbox("Gender", ["female", "male", "other"])
    course = st.selectbox("Course", ["ba", "bba", "bca", "bcom", "bsc", "btech", "diploma"])
    internet_access = st.selectbox("Internet Access", ["no", "yes"])
    study_method = st.selectbox("Study Method", ["coaching", "group study", "mixed", "online videos", "self-study"])

sleep_quality = st.selectbox("Sleep Quality", ["low", "medium", "high"])
facility_rating = st.selectbox("Facility Rating", ["poor", "average", "good"])
exam_difficulty = st.selectbox("Exam Difficulty", ["easy", "medium", "hard"])

if st.button("📌 Predict"):
    raw = {
        "id": 0,
        "age": age,
        "gender": gender,
        "course": course,
        "study_hours": study_hours,
        "class_attendance": class_attendance,
        "internet_access": internet_access,
        "sleep_hours": sleep_hours,
        "sleep_quality": sleep_quality,
        "study_method": study_method,
        "facility_rating": facility_rating,
        "exam_difficulty": exam_difficulty,
    }

    pred = predict_score(model, scaler, feature_columns, raw)
    st.success(f"Predicted Exam Score: **{pred:.2f}** / 100")

    # save to DB
    uid = st.session_state.user["id"]
    execute("""
        INSERT INTO predictions
        (user_id, age, gender, course, internet_access, study_method, sleep_quality,
         facility_rating, exam_difficulty, study_hours, class_attendance, sleep_hours, predicted_score)
        VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)
    """, (
        uid, age, gender, course, internet_access, study_method, sleep_quality,
        facility_rating, exam_difficulty, study_hours, class_attendance, sleep_hours, pred
    ))

    st.info("Saved to database.")
