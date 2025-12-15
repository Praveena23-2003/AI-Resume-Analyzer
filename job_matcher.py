from sklearn.feature_extraction.text import CountVectorizer
from sentence_transformers import SentenceTransformer, util

model = SentenceTransformer("all-MiniLM-L6-v2")

def keyword_match(resume_text, jd_text):
    vectorizer = CountVectorizer(stop_words="english")
    resume_words = vectorizer.fit([resume_text]).get_feature_names_out()
    jd_words = vectorizer.fit([jd_text]).get_feature_names_out()
    
    match = set(resume_words) & set(jd_words)
    missing = set(jd_words) - set(resume_words)
    
    return list(match), list(missing)

def semantic_match(resume_text, jd_text):
    emb_resume = model.encode(resume_text, convert_to_tensor=True)
    emb_jd = model.encode(jd_text, convert_to_tensor=True)

    similarity = util.pytorch_cos_sim(emb_resume, emb_jd)
    return float(similarity[0][0])
