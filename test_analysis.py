
from analyzer import read_resume, analyze_resume


resume = read_resume("sample_resume.pdf")


job_description = """
We are looking for a Python Developer.

Required Skills:
Python, SQL, Django, Git, Problem Solving.

Education:
B.Tech Computer Science.
"""


result = analyze_resume(resume, job_description)


print("RESUME ANALYSIS REPORT")
print("----------------------")
print(result)
