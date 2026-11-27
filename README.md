# AI Resume Analyzer

An AI-powered Resume Analyzer built using Python, Streamlit, and Llama 3.2. This project helps candidates analyze their resumes against job descriptions and identify skill gaps.

## Features

- Upload resumes in PDF format.
- Extract text from resumes automatically.
- Compare resume skills with job requirements.
- Calculate resume match percentage.
- Identify matching and missing skills.
- Generate AI-powered resume analysis reports.
- Download analysis reports as PDF.
- Simple and interactive Streamlit dashboard.

## Application Dashboard

![AI Resume Analyzer Dashboard](dashboard.png)

## Technologies Used

- Python
- Streamlit
- Llama 3.2 (Ollama)
- PyMuPDF
- Requests

## Project Structure

```text
AI-Resume-Analyzer/
│
├── app.py
├── analyzer.py
├── dashboard.png
├── requirements.txt
├── README.md
├── create_resume.py
├── test_resume.py
└── test_analysis.py
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/ydhanlal04-maker/AI-Resume-Analyzer.git
cd AI-Resume-Analyzer
```

### 2. Create a virtual environment

```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Install Ollama and download the AI model

Install Ollama from https://ollama.com/

Then run:

```bash
ollama pull llama3.2
```

### 5. Start the application

```bash
streamlit run app.py
```

## How It Works

1. Upload your resume in PDF format.
2. Enter the job description.
3. Click the analysis button.
4. View your resume match score.
5. Check matching and missing skills.
6. Read the AI-generated analysis report.
7. Download your report as a PDF.

## Project Purpose

The goal of this project is to help students and job seekers understand how well their resumes match specific job descriptions and identify areas for improvement.

## Developer

**Dhanlal Yadav**

B.Tech Computer Science Student

GitHub: https://github.com/ydhanlal04-maker

---

If you find this project useful, feel free to explore the repository.