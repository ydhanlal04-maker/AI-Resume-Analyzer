
import pymupdf

pdf = pymupdf.open()

page = pdf.new_page()

resume = """
SAMPLE RESUME

Name: Rahul Sharma
Email: rahul@gmail.com

Education:
B.Tech Computer Science
Third Semester

Skills:
Python, C++, Java, HTML, CSS

Projects:
Student Management System
Portfolio Website

Experience:
Fresher
"""

page.insert_text((50, 50), resume, fontsize=12)

pdf.save("sample_resume.pdf")

pdf.close()

print("Sample Resume PDF Created Successfully!")
