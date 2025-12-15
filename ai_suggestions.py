from transformers import pipeline

generator = pipeline("text2text-generation", model="google/flan-t5-base")

def improve_summary(summary):
    prompt = f"Rewrite this resume summary professionally and clearly:\n{summary}"
    return generator(prompt, max_length=150)[0]["generated_text"]

def add_missing_skills(missing_skills):
    prompt = f"Suggest 3 resume bullet points that include these skills: {', '.join(missing_skills)}"
    return generator(prompt, max_length=150)[0]["generated_text"]

def tailor_resume(jd_text, resume_text):
    prompt = f"Improve this resume to match the job description:\nJob Description: {jd_text}\nResume: {resume_text}"
    return generator(prompt, max_length=200)[0]["generated_text"]
