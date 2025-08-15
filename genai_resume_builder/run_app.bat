@echo off
cd /d "c:\Users\DELL\Downloads\genai_resume_builder"
call .venv\Scripts\activate.bat
echo Starting Streamlit Resume Builder...
.venv\Scripts\python.exe -m streamlit run app.py --server.headless true --server.port 8501
pause
