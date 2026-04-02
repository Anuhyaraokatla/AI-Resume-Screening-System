import pdfplumber
import docx
import re
import nltk
from nltk.corpus import stopwords
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# Download stopwords (only runs first time)
nltk.download('stopwords')

# 🔹 1. Extract text from PDF / DOCX
def extract_text(file):
    text = ""

    # For PDF files
    if file.name.endswith('.pdf'):
        with pdfplumber.open(file) as pdf:
            for page in pdf.pages:
                text += page.extract_text() or ""

    # For DOCX files
    elif file.name.endswith('.docx'):
        doc = docx.Document(file)
        for para in doc.paragraphs:
            text += para.text

    return text


# 🔹 2. Clean text (NLP preprocessing)
def clean_text(text):
    text = text.lower()  # convert to lowercase
    text = re.sub(r'[^a-z ]', '', text)  # remove special characters

    stop_words = set(stopwords.words('english'))
    words = text.split()

    cleaned = [word for word in words if word not in stop_words]

    return " ".join(cleaned)


# 🔹 3. Calculate similarity (AI matching)
def get_similarity(resume, job_desc):
    vectorizer = TfidfVectorizer()
    vectors = vectorizer.fit_transform([resume, job_desc])

    similarity = cosine_similarity(vectors[0], vectors[1])

    return similarity[0][0]


# 🔹 4. Extract skills from text
def extract_skills(text):
    skills_list = [
        "python", "java", "c++", "sql", "machine learning",
        "data analysis", "communication", "teamwork",
        "leadership", "excel", "html", "css", "javascript",
        "customer service", "sales", "billing", "pos"
    ]

    text = text.lower()
    found_skills = []

    for skill in skills_list:
        if skill in text:
            found_skills.append(skill)

    return found_skills


# 🔹 5. Compare skills (Matched & Missing)
def compare_skills(jd_skills, resume_skills):
    matched = list(set(jd_skills) & set(resume_skills))
    missing = list(set(jd_skills) - set(resume_skills))

    return matched, missing