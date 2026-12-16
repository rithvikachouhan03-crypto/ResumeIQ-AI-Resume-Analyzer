
import re


def check_resume_quality(resume_text):

    results = {}

    # Check email address
    email_pattern = r'[\w\.-]+@[\w\.-]+\.\w+'
    results["Email Address"] = bool(
        re.search(email_pattern, resume_text)
    )

    # Check phone number
    phone_pattern = r'\b\d{10}\b'
    results["Phone Number"] = bool(
        re.search(phone_pattern, resume_text)
    )

    # Check important resume sections
    sections = {
        "Education": ["education", "academic"],
        "Experience": ["experience", "internship", "work history"],
        "Projects": ["projects", "project"],
        "Skills": ["skills", "technical skills"],
        "Certifications": ["certifications", "certificates"],
        "Achievements": ["achievements", "awards"]
    }

    text_lower = resume_text.lower()

    for section, keywords in sections.items():

        results[section] = any(
            keyword in text_lower
            for keyword in keywords
        )

    # Check resume length
    word_count = len(resume_text.split())

    results["Word Count"] = word_count

    results["Length Check"] = (
        200 <= word_count <= 1000
    )

    # Calculate quality score
    checks = [
        results["Email Address"],
        results["Phone Number"],
        results["Education"],
        results["Experience"],
        results["Projects"],
        results["Skills"],
        results["Certifications"],
        results["Achievements"],
        results["Length Check"]
    ]

    score = round(
        (sum(checks) / len(checks)) * 100
    )

    results["Quality Score"] = score

    return results
