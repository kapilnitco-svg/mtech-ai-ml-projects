"""Simple Streamlit interface for complaint department routing."""
from pathlib import Path
import joblib
import streamlit as st

MODEL_PATH = Path("artifacts/complaint_model.joblib")
st.set_page_config(page_title="Civic Complaint Router", page_icon="🏛️")
st.title("Government Complaint Classification")
st.write("Enter a complaint to receive a suggested department. A human official must review the recommendation.")
if not MODEL_PATH.exists():
    st.warning("Model not found. Follow the README instructions to generate demo data and train a model.")
    st.stop()
model = joblib.load(MODEL_PATH)
complaint = st.text_area("Complaint description", placeholder="Describe the issue...")
if st.button("Suggest department", type="primary", disabled=not complaint.strip()):
    prediction = model.predict([complaint.strip()])[0]
    st.success(f"Suggested department: {prediction}")
    st.caption("This is a decision-support suggestion, not an official routing or case submission.")
