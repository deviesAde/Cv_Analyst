# 📄 CV Analyst AI

An AI-powered professional profile optimizer that provides **ruthless, objective, and brutally honest** career feedback. Built with a minimalist Vercel-inspired aesthetic, this tool goes beyond simple parsing to challenge your professional narrative.

![Vercel Design](https://img.shields.io/badge/Design-Vercel%20Geist-black?style=flat-square)
![Groq AI](https://img.shields.io/badge/AI-Groq%20Llama%203.3-blue?style=flat-square)
![FastAPI](https://img.shields.io/badge/Backend-FastAPI-009688?style=flat-square)

## ✨ Core Features

- **Ruthless AI Recruiter**: Forget generic advice. Get brutal feedback that exposes blind spots and career dead-ends.
- **Vercel Aesthetic**: High-contrast minimalist UI supporting **Dark/Light modes** based on system preferences.
- **Profile Analytics**: Instant calculation of "Candidate Strength" with interactive bar charts.
- **Entity & Skill Extraction**: Automated detection of roles, contact info, and core competencies using Spacy and Hugging Face models.
- **Career Path Mapping**: Strategic 3-step guidance to reach the top 1% of your field.
- **Bilingual Intelligence**: Seamlessly handles CVs in **English** and **Indonesian**, maintaining language consistency in responses.

## 🛠️ Tech Stack

- **Backend**: FastAPI (Python)
- **AI Core**: Groq Cloud Services (Llama-3.3-70b-versatile)
- **NLP Engine**: Spacy, Sentence Transformers, Hugging Face Transformers
- **Frontend**: Vanilla HTML5, CSS3 (Geist Design System), Chart.js
- **Containerization**: Docker & Docker Compose

## 🚀 Getting Started

### Prerequisites

- [Docker](https://www.docker.com/products/docker-desktop/) & [Docker Compose](https://docs.docker.com/compose/install/)
- A **Groq API Key** (Get one at [console.groq.com](https://console.groq.com/))

### Setup via Docker (Recommended)

1. **Clone the repository**:
   ```bash
   git clone <repository_url>
   cd cv_analyst
   ```

2. **Configure Environment Variables**:
   Create a `.env` file in the root directory:
   ```env
   GROQ_API_KEY=your_actual_api_key_here
   ```

3. **Launch the Application**:
   ```bash
   docker-compose up -d --build
   ```

4. **Open the Dashboard**:
   Navigate to [http://localhost:8000](http://localhost:8000)

### Manual Setup (Development)

1. **Install Python dependencies**:
   ```bash
   pip install -r requirements.txt
   python -m spacy download en_core_web_sm
   ```

2. **Launch with Uvicorn**:
   ```bash
   uvicorn src.main:app --reload
   ```

## 🔒 Privacy & Security

- CVs are processed locally for analysis.
- Sensitive environment variables are managed via `.env` (automatically ignored by Git).
- Minimal data persistence; designed for stateless analysis.

---

*Note: Use the AI's "ruthless" feedback as a strategic tool, not as personal discouragement. The goal is professional excellence through objectivity.*
