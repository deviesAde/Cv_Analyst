import spacy
import re
from sentence_transformers import SentenceTransformer, util
import torch
from transformers import pipeline

class CVAnalyzer:
    def __init__(self, spacy_model="en_core_web_sm", transformer_model="all-MiniLM-L6-v2"):
        try:
            self.nlp = spacy.load(spacy_model)
        except OSError:
            import os
            os.system(f"python -m spacy download {spacy_model}")
            self.nlp = spacy.load(spacy_model)
            
        self.transformer = SentenceTransformer(transformer_model)
        
        self.ner_pipeline = pipeline("ner", model="yashpwr/resume-ner-bert-v2", aggregation_strategy="simple")
        
        self.skill_db = [
            "python", "javascript", "typescript", "react", "node.js", "docker", 
            "kubernetes", "fastapi", "django", "flask", "postgresql", "mongodb",
            "sql", "nosql", "aws", "azure", "gcp", "tensorflow", "pytorch", 
            "nlp", "computer vision", "machine learning", "deep learning",
            "html", "css", "tailwind", "next.js", "vue.js", "git", "ci/cd",
            "scikit-learn", "pandas", "numpy", "java", "spring boot", "go",
            "rust", "c++", "c#", "php", "laravel", "flutter", "react native"
        ]

    def extract_entities(self, text):
        ner_results = self.ner_pipeline(text[:2000])
        
        name = "Unknown"
        designation = "Professional"
        
        for ent in ner_results:
            group = ent['entity_group']
            word = ent['word'].strip()
            
            if group in ['Name', 'NAME', 'Person', 'PERSON'] and name == "Unknown":
                name = word
            elif group in ['Designation', 'DESIGNATION', 'Role', 'ROLE', 'JobTitle'] and designation == "Professional":
                designation = word
            
            if name != "Unknown" and designation != "Professional":
                break
        
        if name == "Unknown":
            doc = self.nlp(text[:1000])
            name = next((ent.text for ent in doc.ents if ent.label_ == "PERSON"), "Unknown")
        
        email_pattern = r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}'
        email = re.search(email_pattern, text)
        email = email.group(0) if email else None
        
        phone_pattern = r'(\+?\d{1,3}[-.\s]?)?\(?\d{3}\)?[-.\s]?\d{3}[-.\s]?\d{4,6}'
        phone = re.search(phone_pattern, text)
        phone = phone.group(0) if phone else None
        
        return name, email, phone, designation

    def extract_skills(self, text):
        text_lower = text.lower()
        detected_skills = []
        for skill in self.skill_db:
            pattern = r'\b' + re.escape(skill.lower()) + r'\b'
            if re.search(pattern, text_lower):
                detected_skills.append(skill)
        
        return list(set(detected_skills))

    def calculate_score(self, skills, name, has_contact):
        score = 0
        
        score += min(len(skills) * 8, 60)
        
        if name and name != "Unknown": score += 20
        if has_contact: score += 20
        
        prediction = "LOW"
        if score >= 70: prediction = "HIGH"
        elif score >= 40: prediction = "MEDIUM"
        
        return score, prediction

    def match_job_similarity(self, cv_text, job_description):
        embeddings1 = self.transformer.encode(cv_text, convert_to_tensor=True)
        embeddings2 = self.transformer.encode(job_description, convert_to_tensor=True)
        cosine_score = util.cos_sim(embeddings1, embeddings2)
        return float(cosine_score[0][0])
