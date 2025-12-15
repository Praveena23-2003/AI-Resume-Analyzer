import openai

openai.api_key = "YOUR_API_KEY"

def improve_summary(summary_text):
    prompt = f"""
    Improve the following resume summary in a professional and strong tone. 
    Make it concise, ATS-friendly, and suitable for a Python Developer role.

    Summary:
    {summary_text}
    """

    response = openai.ChatCompletion.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}]
    )
    return response.choices[0].message["content"]


def add_missing_skills(missing_keywords):
    prompt = f"""
    The following are missing keywords from a Job Description. 
    Suggest how to add these keywords naturally into a resume:

    Missing keywords: {', '.join(missing_keywords)}

    Provide bullet points.
    """

    response = openai.ChatCompletion.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}]
    )
    return response.choices[0].message["content"]


def tailor_resume(resume_text, job_description):
    prompt = f"""
    Modify the following resume content to match this job description.

    Resume:
    {resume_text}

    Job Description:
    {job_description}

    Provide:
    - Improved summary
    - Added relevant skills
    - Tailored experience bullets
    """

    response = openai.ChatCompletion.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}]
    )
    return response.choices[0].message["content"]
