
import streamlit as st
from analyzer import read_resume, analyze_resume, match_skills
import pymupdf as fitz
import textwrap
import os


st.set_page_config(
    page_title="AI Resume Analyzer",
    page_icon="📄",
    layout="wide"
)


def create_pdf_report(report):

    pdf = fitz.open()
    lines = []

    for line in report.split("\n"):
        wrapped_lines = textwrap.wrap(line, width=90)

        if wrapped_lines:
            lines.extend(wrapped_lines)
        else:
            lines.append("")

    for i in range(0, len(lines), 45):
        page = pdf.new_page()
        page_text = "\n".join(lines[i:i + 45])

        page.insert_text(
            (50, 50),
            page_text,
            fontsize=10,
            color=(0.09, 0.15, 0.32)
        )

    pdf_bytes = pdf.tobytes()
    pdf.close()

    return pdf_bytes


st.markdown("""
<style>

.stApp {
    background: #F5F7FC !important;
    color: #172554 !important;
}

[data-testid="stAppViewContainer"],
[data-testid="stMain"] {
    background: #F5F7FC !important;
}

[data-testid="stHeader"] {
    background: #F5F7FC !important;
}

.block-container {
    max-width: 1100px !important;
    margin-left: auto !important;
    margin-right: auto !important;
    padding-top: 2.5rem !important;
    padding-bottom: 2rem !important;
}

[data-testid="stMain"] h1,
[data-testid="stMain"] h2,
[data-testid="stMain"] h3,
[data-testid="stMain"] h4,
[data-testid="stMain"] p,
[data-testid="stMain"] li,
[data-testid="stMain"] label,
[data-testid="stMain"] strong,
[data-testid="stMain"] [data-testid="stMetricValue"],
[data-testid="stMain"] [data-testid="stMetricLabel"] {
    color: #172554 !important;
    -webkit-text-fill-color: #172554 !important;
    opacity: 1 !important;
}

[data-testid="stSidebar"] {
    background: #111B36 !important;
    border-right: 1px solid #263657 !important;
}

[data-testid="stSidebar"] [data-testid="stMarkdownContainer"] p,
[data-testid="stSidebar"] [data-testid="stMarkdownContainer"] h1,
[data-testid="stSidebar"] [data-testid="stMarkdownContainer"] h2,
[data-testid="stSidebar"] [data-testid="stMarkdownContainer"] h3,
[data-testid="stSidebar"] [data-testid="stMarkdownContainer"] strong {
    color: #FFFFFF !important;
    -webkit-text-fill-color: #FFFFFF !important;
}

[data-testid="stSidebar"] [data-testid="stCaptionContainer"] {
    color: #CBD5E1 !important;
}

[data-testid="stSidebar"] hr {
    border-color: #35435F !important;
}

.main-header {
    background: linear-gradient(120deg, #DCE9FF, #C7D9FF, #E9DEFF);
    padding: 34px;
    border-radius: 20px;
    margin: 12px 0 30px 0;
    border: 1px solid #D5DFFF;
}

.main-header h1 {
    color: #14264B !important;
    -webkit-text-fill-color: #14264B !important;
    font-size: 36px;
    font-weight: 800;
    margin-bottom: 10px;
}

.main-header p {
    color: #263B65 !important;
    -webkit-text-fill-color: #263B65 !important;
    font-size: 17px;
}

.section-heading {
    color: #172554 !important;
    font-size: 25px;
    font-weight: 800;
    margin-bottom: 15px;
}

.upload-heading {
    font-size: 24px;
    font-weight: 800;
    color: #172554 !important;
    margin-bottom: 8px;
}

.upload-description {
    color: #475569 !important;
    font-size: 15px;
    margin-bottom: 22px;
}

[data-testid="stVerticalBlockBorderWrapper"] {
    background: #FFFFFF !important;
    border: 1px solid #DCE4F1 !important;
    border-radius: 16px !important;
    padding: 18px !important;
    box-shadow: 0 3px 12px rgba(15, 23, 42, 0.04);
}

[data-testid="stFileUploader"] {
    background: #FFFFFF !important;
    border: 2px dashed #93C5FD !important;
    border-radius: 14px !important;
    padding: 18px !important;
}

[data-testid="stFileUploader"] section {
    background: #FFFFFF !important;
}

[data-testid="stFileUploader"] [data-testid="stFileUploaderDropzone"] {
    background: #FFFFFF !important;
    border: none !important;
}

[data-testid="stFileUploader"] p,
[data-testid="stFileUploader"] span,
[data-testid="stFileUploader"] label {
    color: #172554 !important;
    -webkit-text-fill-color: #172554 !important;
    opacity: 1 !important;
}

[data-testid="stFileUploader"] small,
[data-testid="stFileUploader"] small * {
    color: #2563EB !important;
    -webkit-text-fill-color: #2563EB !important;
    font-weight: 700 !important;
    opacity: 1 !important;
    visibility: visible !important;
}

[data-testid="stFileUploader"] svg {
    color: #4338CA !important;
    stroke: #4338CA !important;
    opacity: 1 !important;
}

[data-testid="stFileUploader"] button {
    background: #4338CA !important;
    border: none !important;
    border-radius: 9px !important;
}

[data-testid="stFileUploader"] button,
[data-testid="stFileUploader"] button * {
    color: #FFFFFF !important;
    -webkit-text-fill-color: #FFFFFF !important;
}

div[data-testid="stTextArea"] textarea {
    background: #FFFFFF !important;
    color: #172554 !important;
    -webkit-text-fill-color: #172554 !important;
    border: 1.5px solid #CBD5E1 !important;
    border-radius: 12px !important;
    padding: 14px !important;
    font-size: 15px !important;
}

div[data-testid="stTextArea"] textarea::placeholder {
    color: #64748B !important;
    -webkit-text-fill-color: #64748B !important;
    opacity: 1 !important;
}

div[data-testid="stTextArea"] textarea:focus {
    border: 2px solid #6366F1 !important;
    box-shadow: 0 0 0 2px rgba(99, 102, 241, 0.12) !important;
}

div[data-testid="stButton"] > button {
    background: linear-gradient(90deg, #4338CA, #6366F1) !important;
    color: #FFFFFF !important;
    -webkit-text-fill-color: #FFFFFF !important;
    border: none !important;
    border-radius: 11px !important;
    min-height: 45px !important;
    font-weight: 700 !important;
    transition: 0.2s ease;
}

div[data-testid="stButton"] > button:hover {
    background: linear-gradient(90deg, #3730A3, #4F46E5) !important;
    border: none !important;
    transform: translateY(-1px);
}

div[data-testid="stButton"] > button p,
div[data-testid="stButton"] > button span {
    color: #FFFFFF !important;
    -webkit-text-fill-color: #FFFFFF !important;
}

[data-testid="stSidebar"] div[data-testid="stButton"] > button {
    background: #4338CA !important;
    border: 1px solid #6259E8 !important;
    min-height: 48px !important;
}

[data-testid="stSidebar"] div[data-testid="stButton"] > button:hover {
    background: #5B52E8 !important;
}

div[data-testid="stDownloadButton"] button {
    background: #4338CA !important;
    color: #FFFFFF !important;
    border: none !important;
    border-radius: 10px !important;
    min-height: 45px !important;
}

div[data-testid="stDownloadButton"] button * {
    color: #FFFFFF !important;
    -webkit-text-fill-color: #FFFFFF !important;
}

.status-success {
    background: #FFFFFF !important;
    color: #166534 !important;
    border: 1px solid #86EFAC !important;
    border-left: 5px solid #16A34A !important;
    border-radius: 10px !important;
    padding: 15px 18px !important;
    font-size: 15px !important;
    font-weight: 700 !important;
    margin-top: 12px !important;
}

.status-warning {
    background: #FFFFFF !important;
    color: #000000 !important;
    border: 1px solid #CBD5E1 !important;
    border-left: 5px solid #F59E0B !important;
    border-radius: 10px !important;
    padding: 15px 18px !important;
    font-size: 15px !important;
    font-weight: 700 !important;
    margin-top: 12px !important;
}

.status-error {
    background: #FFFFFF !important;
    color: #991B1B !important;
    border: 1px solid #FCA5A5 !important;
    border-left: 5px solid #DC2626 !important;
    border-radius: 10px !important;
    padding: 15px 18px !important;
    font-size: 15px !important;
    font-weight: 700 !important;
}

.match-message {
    background: #FFFFFF !important;
    border: 1px solid #A7F3D0 !important;
    border-left: 5px solid #059669 !important;
    border-radius: 12px !important;
    padding: 18px 20px !important;
    margin-top: 8px !important;
    color: #064E3B !important;
    -webkit-text-fill-color: #064E3B !important;
    font-size: 16px !important;
    font-weight: 700 !important;
}

.no-analysis-message {
    background: #FFFFFF !important;
    color: #000000 !important;
    -webkit-text-fill-color: #000000 !important;
    padding: 18px !important;
    border: 1px solid #CBD5E1 !important;
    border-radius: 12px !important;
    font-weight: 700 !important;
    font-size: 16px !important;
}

[data-testid="stMetric"] {
    background: #FFFFFF !important;
    border: 1px solid #DCE4F1 !important;
    border-radius: 14px !important;
    padding: 18px !important;
}

[data-testid="stMetricLabel"],
[data-testid="stMetricValue"] {
    color: #172554 !important;
    -webkit-text-fill-color: #172554 !important;
}

[data-testid="stProgressBar"] {
    background: #E2E8F0 !important;
    border-radius: 20px !important;
}

[data-testid="stProgressBar"] > div > div {
    background: #4F46E5 !important;
}

[data-testid="stAlert"] {
    background: #FFFFFF !important;
    border: 1px solid #CBD5E1 !important;
}

[data-testid="stAlert"] p,
[data-testid="stAlert"] span {
    color: #000000 !important;
    -webkit-text-fill-color: #000000 !important;
}

.stSpinner p {
    color: #172554 !important;
    -webkit-text-fill-color: #172554 !important;
}

</style>
""", unsafe_allow_html=True)


if "current_page" not in st.session_state:
    st.session_state.current_page = "Dashboard"

if "analysis_result" not in st.session_state:
    st.session_state.analysis_result = None


with st.sidebar:

    st.markdown("# 📄 AI Resume")
    st.markdown("### Analyzer")
    st.caption("Analyze • Improve • Get Hired")

    st.divider()

    if st.button("🏠 Dashboard", use_container_width=True):
        st.session_state.current_page = "Dashboard"
        st.rerun()

    if st.button("📊 Resume Analysis", use_container_width=True):
        st.session_state.current_page = "Resume Analysis"
        st.rerun()

    if st.button("💡 Resume Tips", use_container_width=True):
        st.session_state.current_page = "Resume Tips"
        st.rerun()

    if st.button("ℹ️ About Project", use_container_width=True):
        st.session_state.current_page = "About Project"
        st.rerun()

    st.divider()

    st.markdown("""
    <div style="
        background:#1E2B46;
        border:1px solid #64748B;
        border-radius:12px;
        padding:16px;
        color:#FFFFFF;
        font-size:14px;
        line-height:1.6;
    ">
        <strong style="color:#FFFFFF;">💡 Resume Assistant</strong><br>
        Improve your resume with AI-powered insights.
    </div>
    """, unsafe_allow_html=True)


if st.session_state.current_page == "Dashboard":

    st.markdown("""
    <div class="main-header">
        <h1>🎯 AI Resume Analyzer</h1>
        <p>Analyze your resume, identify skill gaps and improve your job opportunities.</p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown(
        '<p class="upload-heading">📄 Upload Your Resume</p>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<p class="upload-description">Upload your latest resume in PDF format. Our AI will analyze it against your target job description.</p>',
        unsafe_allow_html=True
    )

    col1, col2 = st.columns(2, gap="large")

    with col1:

        with st.container(border=True):

            st.markdown("### 📎 Your Resume")

            uploaded_file = st.file_uploader(
                "Choose a PDF file",
                type=["pdf"],
                key="resume_upload",
                label_visibility="collapsed"
            )

            if uploaded_file is not None:

                st.markdown(
                    '<div class="status-success">✓ Resume uploaded successfully.</div>',
                    unsafe_allow_html=True
                )

    with col2:

        with st.container(border=True):

            st.markdown("### 💼 Target Job Description")

            job_description = st.text_area(
                "Paste the job requirements below",
                height=190,
                placeholder="Example:\nPython, Java, SQL, Django, Flask, HTML, CSS, Git...",
                key="job_description"
            )

    st.write("")

    if st.button("🚀 Analyze My Resume", use_container_width=True):

        if uploaded_file is not None and job_description.strip():

            try:

                os.makedirs("uploads", exist_ok=True)

                with open("uploads/resume.pdf", "wb") as file:
                    file.write(uploaded_file.getbuffer())

                resume_text = read_resume("uploads/resume.pdf")

                if not resume_text.strip():

                    st.markdown(
                        '<div class="status-error">No readable text found in this PDF.</div>',
                        unsafe_allow_html=True
                    )

                    st.stop()

                with st.spinner("Analyzing your resume with AI..."):

                    matching_skills, missing_skills = match_skills(
                        resume_text,
                        job_description
                    )

                    total_skills = (
                        len(matching_skills) + len(missing_skills)
                    )

                    if total_skills > 0:
                        match_score = (
                            len(matching_skills) / total_skills
                        ) * 100
                    else:
                        match_score = 0

                    result = analyze_resume(
                        resume_text,
                        job_description
                    )

                st.session_state.analysis_result = {
                    "score": match_score,
                    "matching": matching_skills,
                    "missing": missing_skills,
                    "report": result
                }

                st.session_state.current_page = "Resume Analysis"
                st.rerun()

            except Exception as error:

                st.markdown(
                    f'<div class="status-error">Something went wrong: {error}</div>',
                    unsafe_allow_html=True
                )

        else:

            st.markdown(
                '<div class="status-warning">⚠ Please upload a resume and enter job description.</div>',
                unsafe_allow_html=True
            )


elif st.session_state.current_page == "Resume Analysis":

    st.markdown(
        '<p class="section-heading">📊 Resume Analysis Results</p>',
        unsafe_allow_html=True
    )

    data = st.session_state.analysis_result

    if data is None:

        st.markdown(
            '<div class="no-analysis-message">No analysis available. Please go to Dashboard and upload your resume.</div>',
            unsafe_allow_html=True
        )

    else:

        col1, col2 = st.columns(2)

        with col1:

            st.metric(
                "Keyword Match",
                f"{data['score']:.2f}%"
            )

            st.progress(int(data["score"]))

        with col2:

            st.markdown(
                f'<div class="match-message">✓ Your resume matches {data["score"]:.2f}% of the detected required skills.</div>',
                unsafe_allow_html=True
            )

        st.divider()

        st.markdown(
            '<p class="section-heading">🎯 Skills Analysis</p>',
            unsafe_allow_html=True
        )

        col1, col2 = st.columns(2)

        with col1:

            with st.container(border=True):

                st.markdown("### 🟢 Matching Skills")

                if data["matching"]:
                    for skill in data["matching"]:
                        st.write("✓", skill)
                else:
                    st.write("No matching skills found.")

        with col2:

            with st.container(border=True):

                st.markdown("### 🔴 Missing Skills")

                if data["missing"]:
                    for skill in data["missing"]:
                        st.write("✕", skill)
                else:
                    st.write("No missing skills found.")

        st.divider()

        st.markdown(
            '<p class="section-heading">🤖 AI Resume Analysis Report</p>',
            unsafe_allow_html=True
        )

        with st.container(border=True):
            st.markdown(data["report"])

        pdf_report = create_pdf_report(data["report"])

        st.download_button(
            label="📥 Download Analysis Report",
            data=pdf_report,
            file_name="Resume_Analysis_Report.pdf",
            mime="application/pdf",
            use_container_width=True
        )

        if st.button("⬅ Back to Dashboard", use_container_width=True):
            st.session_state.current_page = "Dashboard"
            st.rerun()


elif st.session_state.current_page == "Resume Tips":

    st.markdown(
        '<p class="section-heading">💡 Resume Improvement Tips</p>',
        unsafe_allow_html=True
    )

    tips = [
        ("1. Keep Your Resume Simple", "Use a clean and professional format."),
        ("2. Add Relevant Skills", "Mention skills related to the job description."),
        ("3. Highlight Your Projects", "Explain your projects, technologies and contributions."),
        ("4. Add GitHub Links", "Include your GitHub repositories and live project links."),
        ("5. Use Action Words", "Use words like Developed, Created, Designed and Implemented."),
        ("6. Avoid Spelling Mistakes", "Check grammar, formatting and spelling before applying.")
    ]

    for heading, description in tips:

        with st.container(border=True):
            st.markdown(f"### {heading}")
            st.write(description)


elif st.session_state.current_page == "About Project":

    st.markdown(
        '<p class="section-heading">ℹ️ About AI Resume Analyzer</p>',
        unsafe_allow_html=True
    )

    with st.container(border=True):

        st.markdown("### Project Overview")

        st.write(
            "AI Resume Analyzer is a Python-based application that helps candidates analyze their resumes according to a job description."
        )

        st.markdown("### Technologies Used")

        st.write("""
        - Python
        - Streamlit
        - PyMuPDF
        - Ollama
        - Llama 3.2
        """)

        st.markdown("### Main Features")

        st.write("""
        - PDF Resume Upload
        - Resume Text Extraction
        - Job Skill Matching
        - Resume Match Score
        - AI-Powered Resume Analysis
        - Missing Skills Identification
        - PDF Report Download
        """)


st.divider()

st.caption(
    "AI Resume Analyzer | Built with Python, Streamlit and Llama 3.2"
)
