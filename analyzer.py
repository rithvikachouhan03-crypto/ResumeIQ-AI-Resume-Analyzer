
import re
import math
from collections import Counter

def calculate_match(resume_text, job_description):

    # Convert text into lowercase words
    resume_words = re.findall(r'\b\w+\b', resume_text.lower())
    job_words = re.findall(r'\b\w+\b', job_description.lower())

    if not resume_words or not job_words:
        return 0.0

    # Count word frequency
    resume_count = Counter(resume_words)
    job_count = Counter(job_words)

    # Find common words
    all_words = set(resume_words + job_words)

    # Calculate word vectors
    resume_vector = [resume_count[word] for word in all_words]
    job_vector = [job_count[word] for word in all_words]

    # Calculate cosine similarity
    dot_product = sum(
        a * b for a, b in zip(resume_vector, job_vector)
    )

    resume_magnitude = math.sqrt(
        sum(a * a for a in resume_vector)
    )

    job_magnitude = math.sqrt(
        sum(b * b for b in job_vector)
    )

    if resume_magnitude == 0 or job_magnitude == 0:
        return 0.0

    similarity = dot_product / (
        resume_magnitude * job_magnitude
    )

    return round(similarity * 100, 2)

def find_missing_skills(resume_skills, required_skills):

    missing_skills = []

    for skill in required_skills:
        if skill not in resume_skills:
            missing_skills.append(skill)

    return missing_skills