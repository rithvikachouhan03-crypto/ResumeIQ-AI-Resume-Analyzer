
JOB_ROLES = {
    "Data Analyst": [
        "Python", "SQL", "Excel", "Power BI",
        "Tableau", "Pandas", "NumPy", "Data Analysis"
    ],

    "Machine Learning Engineer": [
        "Python", "Machine Learning", "Scikit-learn",
        "TensorFlow", "PyTorch", "Deep Learning"
    ],

    "AI Engineer": [
        "Python", "Artificial Intelligence",
        "Machine Learning", "Deep Learning",
        "TensorFlow", "PyTorch"
    ],

    "Web Developer": [
        "HTML", "CSS", "JavaScript", "Git", "GitHub"
    ],

    "Software Developer": [
        "Python", "Java", "C++", "SQL",
        "Git", "GitHub", "Problem Solving"
    ],

    "Data Scientist": [
        "Python", "Machine Learning", "SQL",
        "Pandas", "NumPy", "Matplotlib",
        "Data Science", "Statistics"
    ],

    "Cloud Engineer": [
        "Python", "Cloud Computing", "SQL",
        "Java", "Git"
    ]
}


def recommend_job_roles(resume_skills):

    recommendations = []

    for role, required_skills in JOB_ROLES.items():

        matched_skills = [
            skill for skill in required_skills
            if skill.lower() in [
                s.lower() for s in resume_skills
            ]
        ]

        if matched_skills:

            score = round(
                len(matched_skills) / len(required_skills) * 100
            )

            recommendations.append({
                "role": role,
                "score": score,
                "matched_skills": matched_skills,
                "missing_skills": [
                    skill for skill in required_skills
                    if skill.lower() not in [
                        s.lower() for s in resume_skills
                    ]
                ]
            })

    recommendations.sort(
        key=lambda item: item["score"],
        reverse=True
    )

    return recommendations
