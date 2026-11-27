from analyzer import read_resume

file_path = "sample_resume.pdf"

resume_text = read_resume(file_path)

print("RESUME CONTENT:")
print(resume_text)