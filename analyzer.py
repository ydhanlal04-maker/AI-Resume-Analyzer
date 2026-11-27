
import requests
import pymupdf as fitz
import re



def ask_ai(prompt):

    url = "http://localhost:11434/api/generate"

    data = {
        "model": "llama3.2",
        "prompt": prompt,
        "stream": False
    }

    try:
        response = requests.post(url, json=data)
        response.raise_for_status()

        result = response.json()

        return result["response"]

    except Exception as error:
        return "Error: " + str(error)



def read_resume(file_path):

    text = ""

    pdf = fitz.open(file_path)

    for page in pdf:
        text = text + page.get_text()

    pdf.close()

    return text



def match_skills(resume_text, job_description):

    skills = [
        "Python",
        "Java",
        "C++",
        "SQL",
        "MySQL",
        "Django",
        "Flask",
        "HTML",
        "CSS",
        "JavaScript",
        "Git",
        "Problem Solving"
    ]

    resume = resume_text.lower()
    job = job_description.lower()

    matching_skills = []
    missing_skills = []

    for skill in skills:

        skill_lower = skill.lower()

        pattern = r'(?<!\w)' + re.escape(skill_lower) + r'(?!\w)'

        if re.search(pattern, job):

            if re.search(pattern, resume):
                matching_skills.append(skill)

            else:
                missing_skills.append(skill)

    return matching_skills, missing_skills



def analyze_resume(resume_text, job_description):

    matching_skills, missing_skills = match_skills(
        resume_text,
        job_description
    )

    total_skills = len(matching_skills) + len(missing_skills)

    if total_skills > 0:
        match_score = (
            len(matching_skills) / total_skills
        ) * 100
    else:
        match_score = 0

    print("\nResume Match Score:", round(match_score, 2), "%")

    print("\nMatching Skills:", matching_skills)

    print("\nMissing Skills:", missing_skills)

    prompt = f"""
You are a professional resume analyzer.

Analyze the candidate's resume honestly.

RESUME:
{resume_text}

JOB DESCRIPTION:
{job_description}

PYTHON MATCHING SKILLS:
{matching_skills}

PYTHON MISSING SKILLS:
{missing_skills}

PYTHON MATCH SCORE:
{round(match_score, 2)}%

STRICT RULES:

1. Use only information written in the resume.
2. Never invent education, skills, projects or experience.
3. Use the exact matching skills list provided by Python.
4. Use the exact missing skills list provided by Python.
5. Do not add any extra skills to either list.
6. Do not assume the candidate has work experience.
7. If information is unavailable, write "Not Mentioned".
8. Do not change the match score.
9. Do not create fake projects or achievements.
10. Give realistic suggestions for improvement.

Write the report using these sections:

1. Resume Summary
2. Matching Skills
3. Missing Skills
4. Strengths
5. Weaknesses
6. Suggestions for Improvement

Explain each section clearly.
Keep the report simple and professional.
"""

    ai_report = ask_ai(prompt)

    final_report = f"""
RESUME MATCH SCORE: {round(match_score, 2)}%

MATCHING SKILLS:
{matching_skills}

MISSING SKILLS:
{missing_skills}

AI RESUME ANALYSIS REPORT:

{ai_report}
"""

    return final_report


if __name__ == "__main__":

    answer = ask_ai("Explain Python in simple words.")

    print(answer)
