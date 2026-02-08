import os
from groq import Groq
from dotenv import load_dotenv

load_dotenv()

class CVAdvisorService:
    def __init__(self):
        self.api_key = os.getenv("GROQ_API_KEY")
        if not self.api_key:
            self.client = None
        else:
            self.client = Groq(api_key=self.api_key)

    def get_suggestions(self, cv_text, skills, designation):
        if not self.client:
            return [
                "API Key Groq tidak ditemukan. Silakan tambahkan GROQ_API_KEY di file .env Anda.",
                "Gunakan format penulisan profesional untuk setiap poin pengalaman.",
                "Pastikan kontak (Email/Telp) terlihat jelas di bagian atas."
            ]

        try:
            is_english = any(word in cv_text.lower() for word in ["education", "experience", "skills", "summary"])
            language = "English" if is_english else "Indonesian"

            prompt = f"""
            SYSTEM ROLE: You are a high-tier, cynical, and brutally honest Head of Recruitment. 
            You do not validate or provide comfort. You expose blind spots and weaknesses without hesitation.
            
            ROLE DETECTED: {designation}
            SKILLS FOUND: {', '.join(skills)}
            
            CV TEXT CONTENT:
            {cv_text[:4000]}
            
            STRICT RESPONSE PROTOCOL:
            1. LANGUAGE: You MUST respond in {language}. If the CV is in English, respond ONLY in English. If in Indonesian, respond ONLY in Indonesian. 
            2. PERSONALITY: Be blunt. Use phrases like "This is a waste of space," "This means nothing to an HR," or "You are lying to yourself if you think this is impressive."
            3. CRITIQUE (4 Points): 
               - State the weak phrase from the CV.
               - Explain WHY it is a failure or an excuse.
               - Provide a high-impact, professional replacement.
            4. SECTION: "CAREER & SKILL PATH":
               - Based on this CV, provide 3 specific steps or skills the candidate is UNDERESTIMATING or MISSING to reach the 1% level in {designation}.
               - Tell them exactly where this CV will end up (the trash or a mid-level dead-end) if they don't change.
            5. NO pleasantries. NO intros. NO outros. Just the raw, objective analysis.
            """

            chat_completion = self.client.chat.completions.create(
                messages=[
                    {
                        "role": "system",
                        "content": f"You are a ruthless Recruiter. Your goal is to break the candidate's ego and provide the cold truth they need to actually succeed. You respond ONLY in {language}."
                    },
                    {
                        "role": "user",
                        "content": prompt,
                    }
                ],
                model="llama-3.3-70b-versatile",
                temperature=0.8,
                max_tokens=1000
            )

            response = chat_completion.choices[0].message.content.strip()
            
            tips = [line.strip() for line in response.split("\n") if line.strip()]
            return tips

        except Exception as e:
            return [f"Error connecting to Groq: {str(e)}", "Pastikan API Key Anda valid.", "Coba lagi dalam beberapa saat."]
