import streamlit as st
from openai import OpenAI
import pdfkit
from io import BytesIO
import os

# Set up OpenAI client
try:
    client = OpenAI(api_key=st.secrets["OPENAI_API_KEY"])
except:
    st.error("Please set up your OpenAI API key in Streamlit secrets or as an environment variable.")
    st.stop()

st.title("Generative AI Resume Builder")

# User inputs
job_description = st.text_area("Paste Job Description")
user_details = st.text_area("Enter Your Details (Skills, Education, Projects)")

if st.button("Generate Resume"):
    if job_description and user_details:
        prompt = f"Create an ATS-friendly resume in professional tone based on the job description: {job_description} and the user details: {user_details}."
        
        # AI completion
        try:
            response = client.chat.completions.create(
                model="gpt-3.5-turbo",
                messages=[{"role": "user", "content": prompt}],
                temperature=0.7,
                max_tokens=1000
            )
            
            resume_text = response.choices[0].message.content
        except Exception as e:
            st.error(f"Error generating resume: {str(e)}")
            st.stop()
        st.subheader("Generated Resume")
        st.write(resume_text)
        
        # Save to PDF (requires wkhtmltopdf to be installed)
        try:
            html_resume = f"<html><body><pre>{resume_text}</pre></body></html>"
            pdf_bytes = pdfkit.from_string(html_resume, False)
            
            st.download_button(
                label="Download Resume PDF",
                data=pdf_bytes,
                file_name="resume.pdf",
                mime="application/pdf"
            )
        except Exception as e:
            st.warning(f"PDF generation failed: {str(e)}. You can copy the text above manually.")
            st.info("To enable PDF download, install wkhtmltopdf: https://wkhtmltopdf.org/downloads.html")
    else:
        st.warning("Please fill in both fields.")
