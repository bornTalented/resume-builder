import streamlit as st
import json
import os
from resume_generator import create_docx_resume
from html_preview import generate_html_preview

# --- App Setup ---
st.set_page_config(page_title="Resume Builder", layout="wide")

# --- Input Sections ---
st.title("📄 Resume Builder")

# Serve icons as static assets
st.markdown(
    f"""
    <base href="{os.getcwd()}/">
    """,
    unsafe_allow_html=True
)

with open("sample_resume.json", "r") as f:
    default_json = json.dumps(json.load(f), indent=2)

job_description = st.text_area("Enter Job Description (optional)", height=150)
resume_json_text = st.text_area("Paste Resume JSON", default_json, height=400)
try:
    resume_json = json.loads(resume_json_text)
except json.JSONDecodeError as e:
    print("Exception:", e)
    st.error("Invalid JSON")
    st.stop()

if st.button("Generate Resume"):
    try:
        col1, col2 = st.columns([2, 1])

        with col1:
            # Render HTML Preview
            st.markdown(generate_html_preview(resume_json), unsafe_allow_html=True)

        with col2:
            # Generate DOCX File
            buffer = create_docx_resume(resume_json)
            st.download_button("⬇️ Download Resume as DOCX", data=buffer, file_name="Formatted_Resume.docx", mime="application/vnd.openxmlformats-officedocument.wordprocessingml.document")

    except Exception as e:
        st.error(f"Invalid input: {e}")


# streamlit run app.py