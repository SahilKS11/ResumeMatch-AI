
from src.skill_extractor import extract_skills


def compare_resume_to_job(resume_text, job_description):

    # Extract skills from resume
    resume_skills = extract_skills(resume_text)

    # Extract required skills from job description
    job_skills = extract_skills(job_description)

    # Find matching skills
    matched_skills = [
        skill for skill in job_skills
        if skill in resume_skills
    ]

    # Find missing skills
    missing_skills = [
        skill for skill in job_skills
        if skill not in resume_skills
    ]

    # Calculate match percentage
    if len(job_skills) > 0:

        match_percentage = (
            len(matched_skills) / len(job_skills)
        ) * 100

    else:
        match_percentage = 0

    # Return results
    return {
        "resume_skills": resume_skills,
        "job_skills": job_skills,
        "matched_skills": matched_skills,
        "missing_skills": missing_skills,
        "match_percentage": round(match_percentage, 2)
    }
