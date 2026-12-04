"""Streamlit interface for human-reviewed complaint department suggestions."""
from pathlib import Path
import joblib
import streamlit as st

from src.predict import predict_with_margin

MODEL_PATH = Path("artifacts/complaint_model.joblib")
st.set_page_config(page_title="Civic Complaint Router", page_icon="🏛️", layout="centered")
st.title("Government Complaint Classification")
st.caption("AI-assisted department suggestion · Human review required")
st.write(
    "Enter a complaint description to receive a suggested department. "
    "This demo does not submit a case or replace an official decision."
)

if not MODEL_PATH.exists():
    st.warning("Model not found. Train it first using the commands in this project's README.")
    st.stop()

@st.cache_resource
def load_model(path: str):
    return joblib.load(path)

model = load_model(str(MODEL_PATH))
complaint = st.text_area(
    "Complaint description",
    placeholder="Example: Street lights are not working on our road...",
    max_chars=5000,
    height=140,
)
if st.button("Suggest department", type="primary", disabled=not complaint.strip()):
    try:
        result = predict_with_margin(model, complaint)
        st.success(f"Suggested department: {result['predicted_department']}")
        if result["decision_margin"] is not None:
            st.metric("SVM decision margin", result["decision_margin"])
        st.caption(result["score_note"])
        st.info("Please verify the suggestion. A human official must make the final routing decision.")
    except ValueError as exc:
        st.error(str(exc))
