from resume_parser import extract_text
from skill_extractor import extract_skills

resume_file = "sample_resume.txt"

text = extract_text(resume_file)

print("Resume Text:")
print(text)

skills = extract_skills(text)

print("\nSkills Found:")

for skill in skills:
    print("-", skill)