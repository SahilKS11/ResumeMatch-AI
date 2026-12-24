
import re

# Skills database
SKILLS_DATABASE = [
    "Python",
    "Java",
    "C++",
    "C#",
    "JavaScript",
    "HTML",
    "CSS",
    "React",
    "Node.js",
    "SQL",
    "MySQL",
    "MongoDB",
    "Pandas",
    "NumPy",
    "Machine Learning",
    "Deep Learning",
    "Natural Language Processing",
    "NLP",
    "Data Analysis",
    "Data Science",
    "TensorFlow",
    "PyTorch",
    "Scikit-learn",
    "Excel",
    "Git",
    "Docker",
    "FastAPI",
    "Flask"
]


def extract_skills(resume_text):

    detected_skills = []

    # Check each skill in the resume
    for skill in SKILLS_DATABASE:

        pattern = (
            r"(?<!\w)"
            + re.escape(skill)
            + r"(?!\w)"
        )

        if re.search(
            pattern,
            resume_text,
            re.IGNORECASE
        ):
            detected_skills.append(skill)

    return detected_skills
