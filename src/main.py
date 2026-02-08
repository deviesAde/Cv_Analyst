from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.staticfiles import StaticFiles
from fastapi.responses import JSONResponse
import os
import shutil
import uuid

from .analyzer.cv_analyzer import CVAnalyzer
from .parser.file_parser import parse_cv
from .services.advisor_service import CVAdvisorService

app = FastAPI(title="CV Analyst AI")

app.mount("/static", StaticFiles(directory="static"), name="static")

analyzer = CVAnalyzer()
advisor = CVAdvisorService()

@app.post("/upload")
async def upload_cv(file: UploadFile = File(...)):
    file_id = str(uuid.uuid4())
    _, ext = os.path.splitext(file.filename)
    save_path = f"uploads/{file_id}{ext}"
    
    os.makedirs("uploads", exist_ok=True)
    with open(save_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)
        
    try:
        content = parse_cv(save_path)
        
        name, email, phone, designation = analyzer.extract_entities(content)
        skills = analyzer.extract_skills(content)
        score, prediction = analyzer.calculate_score(skills, name, email or phone)
        
        suggestions = advisor.get_suggestions(content, skills, designation=designation)
        
        return {
            "name": name,
            "email": email,
            "phone": phone,
            "designation": designation,
            "skills": skills,
            "score": score,
            "prediction": prediction,
            "suggestions": suggestions
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/")
async def read_index():
    from fastapi.responses import FileResponse
    return FileResponse('static/index.html')
