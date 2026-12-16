
import re

# List of skills our analyzer can identify
SKILLS = [
    "Python",
    "Java",
    "C++",
    "C",
    "HTML",
    "CSS",
    "JavaScript",
    "SQL",
    "MySQL",
    "Machine Learning",
    "Deep Learning",
    "Artificial Intelligence",
    "Data Science",
    "Data Analysis",
    "Pandas",
    "NumPy",
    "Matplotlib",
    "Scikit-learn",
    "TensorFlow",
    "PyTorch",
    "Git",
    "GitHub",
    "Communication",
    "Problem Solving",
    "Leadership",
    "Teamwork",
    "Excel",
    "Power BI",
    "Tableau",
    "Cloud Computing"
]


def extract_skills(text):
    found_skills = []

    for skill in SKILLS:
        pattern = r'\b' + re.escape(skill) + r'\b'

        if re.search(pattern, text, re.IGNORECASE):
            found_skills.append(skill)

    return found_skills
