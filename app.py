from dotenv import load_dotenv
load_dotenv()

import streamlit as st
import os
from pypdf import PdfReader
import google.generativeai as genai


# ✅ Configure Gemini
genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))


# ✅ Extract text from uploaded PDF
def input_pdf_setup(uploaded_file):
    if uploaded_file is not None:
        pdf_reader = PdfReader(uploaded_file)
        text = ""
        for page in pdf_reader.pages:
            text += page.extract_text()
        return text
    else:
        raise FileNotFoundError("No file uploaded")


# ✅ Get Gemini Model Response
def get_gemini_response(prompt_instruction, resume_text, job_description):
    model = genai.GenerativeModel("gemini-2.5-flash")
    response = model.generate_content([
        prompt_instruction,
        "Resume:\n" + resume_text,
        "Job Description:\n" + job_description
    ])
    return response.text


# ✅ Streamlit UI
st.set_page_config(page_title="ATS Resume Expert")
st.header("ATS Tracking System")

job_description = st.text_area("Paste Job Description: ", key="job_input")
uploaded_file = st.file_uploader("Upload your resume (PDF)...", type=["pdf"])

if uploaded_file is not None:
    st.write("✅ PDF Uploaded Successfully")


submit1 = st.button("Tell Me About the Resume")
submit3 = st.button("Percentage Match")

# ✅ Prompts
input_prompt1 = """
You are an experienced Technical Human Resource Manager. 
Review the provided resume against the job description. 
Highlight strengths, weaknesses, and overall evaluation.
"""

input_prompt3 = """
You are an ATS (Applicant Tracking System) scanner with expertise in data science.
Evaluate the resume vs job description.
Return:
1) Percentage match
2) Missing important keywords
3) Final thoughts
"""


# ✅ Actions
if submit1:
    if uploaded_file is not None:
        resume_text = input_pdf_setup(uploaded_file)
        response = get_gemini_response(input_prompt1, resume_text, job_description)
        st.subheader("📌 AI Evaluation")
        st.write(response)
    else:
        st.write("⚠️ Please upload the resume")

elif submit3:
    if uploaded_file is not None:
        resume_text = input_pdf_setup(uploaded_file)
        response = get_gemini_response(input_prompt3, resume_text, job_description)
        st.subheader("📌 ATS Result")
        st.write(response)
    else:
        st.write("⚠️ Please upload the resume")
