skills_db = [
    "Python",
    "SQL",
    "Machine Learning",
    "Deep Learning",
    "NLP",
    "Java",
    "C++",
    "TensorFlow",
    "PyTorch"
]

def extract_skills(text):

    found_skills = []

    for skill in skills_db:

        if skill.lower() in text.lower():
            found_skills.append(skill)

    return found_skills