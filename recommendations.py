
SKILL_RECOMMENDATIONS = {
    "Python": "Learn Python basics, functions, OOPs and libraries.",
    "Java": "Learn Java programming, OOPs and data structures.",
    "SQL": "Practice SQL queries, joins and database management.",
    "Machine Learning": "Study supervised learning, unsupervised learning and model training.",
    "Deep Learning": "Learn neural networks and deep learning frameworks.",
    "Data Science": "Practice data analysis, statistics and machine learning.",
    "Data Analysis": "Learn data cleaning, visualization and data interpretation.",
    "HTML": "Learn HTML structure, tags and forms.",
    "CSS": "Practice styling, layouts and responsive web design.",
    "JavaScript": "Learn DOM manipulation and JavaScript fundamentals.",
    "Communication": "Practice presentations, public speaking and professional communication.",
    "Problem Solving": "Practice coding challenges and logical reasoning.",
    "Git": "Learn version control, commits and branching.",
    "GitHub": "Practice repositories, collaboration and pull requests.",
    "Power BI": "Learn dashboards, data modeling and DAX.",
    "TensorFlow": "Practice building and training neural network models.",
    "PyTorch": "Learn tensors, neural networks and model development.",
    "Cloud Computing": "Explore cloud services, deployment and cloud architecture."
}


def generate_recommendations(missing_skills):

    recommendations = []

    for skill in missing_skills:

        if skill in SKILL_RECOMMENDATIONS:
            recommendations.append({
                "skill": skill,
                "suggestion": SKILL_RECOMMENDATIONS[skill]
            })

        else:
            recommendations.append({
                "skill": skill,
                "suggestion": "Explore courses and practical projects related to this skill."
            })

    return recommendations
