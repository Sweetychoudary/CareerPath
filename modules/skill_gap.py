
import re


CAREER_SKILLS = {
    "Python Developer": [
        "Python",
        "OOP",
        "Data Structures",
        "Algorithms",
        "SQL",
        "Git",
        "REST API",
        "Testing"
    ],

    "Data Analyst": [
        "Python",
        "SQL",
        "Excel",
        "Power BI",
        "Statistics",
        "Pandas",
        "Data Visualization",
        "Data Cleaning"
    ],

    "AI/ML Engineer": [
        "Python",
        "Machine Learning",
        "Deep Learning",
        "NumPy",
        "Pandas",
        "Scikit-learn",
        "SQL",
        "Statistics",
        "Generative AI"
    ],

    "Web Developer": [
        "HTML",
        "CSS",
        "JavaScript",
        "React",
        "Python",
        "SQL",
        "Git",
        "REST API"
    ],

    "Cybersecurity Analyst": [
        "Networking",
        "Linux",
        "Python",
        "Cybersecurity",
        "Operating Systems",
        "Cryptography",
        "Security Tools",
        "SQL"
    ]
}


def detect_skills(resume_text, career_goal):
    """Detect required career skills using resume text."""

    required_skills = CAREER_SKILLS[career_goal]
    resume_text = resume_text.lower()

    matched_skills = []
    missing_skills = []

    for skill in required_skills:
        pattern = r"(?<!\w)" + re.escape(skill.lower()) + r"(?!\w)"

        if re.search(pattern, resume_text):
            matched_skills.append(skill)
        else:
            missing_skills.append(skill)

    return matched_skills, missing_skills


def calculate_readiness(matched_skills, career_goal):
    """Calculate readiness from matched required skills."""

    total_skills = len(CAREER_SKILLS[career_goal])

    if total_skills == 0:
        return 0

    percentage = (len(matched_skills) / total_skills) * 100

    return round(percentage)

