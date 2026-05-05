import re
import spacy
import fitz  # PyMuPDF

nlp = spacy.load("en_core_web_sm")

def extract_text_from_pdf(uploaded_file):
    text = ""
    with fitz.open(stream=uploaded_file.read(), filetype="pdf") as doc:
        for page in doc:
            text += page.get_text()
    return text

def extract_email(text):
    match = re.search(r'\b[\w.-]+?@\w+?\.\w+?\b', text)
    return match.group(0) if match else "Not found"

def extract_phone(text):
    match = re.search(r'\+?\d[\d -]{8,}\d', text)
    return match.group(0) if match else "Not found"

def extract_name(text):
    doc = nlp(text)
    for ent in doc.ents:
        if ent.label_ == "PERSON":
            return ent.text
    return "Not found"

def extract_skills(text, skill_set=None):
    if skill_set is None:
        skill_set = {
            'python', 'java', 'c++', 'sql', 'excel', 'tensorflow', 'pandas',
            'numpy', 'machine learning', 'deep learning', 'data analysis',
            'flask', 'django', 'html', 'css', 'javascript', 'git', 'linux'
        }
    tokens = set(re.findall(r'\b\w+\b', text.lower()))
    matched = skill_set.intersection(tokens)
    return list(matched)

def compare_with_jd(resume_skills, jd_text):
    jd_tokens = set(re.findall(r'\b\w+\b', jd_text.lower()))
    matched = set(resume_skills).intersection(jd_tokens)
    missing = set(resume_skills).difference(jd_tokens)
    score = int(len(matched) / len(resume_skills) * 100) if resume_skills else 0
    return score, list(missing)
