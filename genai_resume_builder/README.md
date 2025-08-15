# Generative AI Resume Builder

A Streamlit-based web app that generates ATS-friendly resumes using OpenAI's GPT model based on job descriptions and user details.

## Features
- Paste job description and personal details
- Generates professional resumes using GPT
- Download resume as PDF

## Installation
```bash
pip install -r requirements.txt
```

## Run
```bash
streamlit run app.py
```

## Environment
Set your OpenAI API key in `.streamlit/secrets.toml`:
```toml
OPENAI_API_KEY="your_api_key_here"
```
