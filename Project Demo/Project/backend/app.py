import os
import sys
from pathlib import Path
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from pydantic import BaseModel

# Add current directory to path
sys.path.append(str(Path(__file__).parent))

from pipeline import translate_sentence, preprocess_text
from knowledge_base import HINDI_KB, MARATHI_KB, HINDI_MAPPINGS, MARATHI_MAPPINGS
from evaluation_data import BENCHMARK_METRICS, ABLATION_STUDY

app = FastAPI(
    title="Context-Guided Indic Translation API",
    description="Backend API for Context-Guided Hindi and Marathi to English Semantic Translation",
    version="1.0.0"
)

# Enable CORS for local development
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class TranslationRequest(BaseModel):
    text: str
    lang: str = "hi"  # "hi" or "mr"
    use_context: bool = True

@app.get("/api/health")
def health_check():
    return {
        "status": "online",
        "supported_languages": [
            {"code": "hi", "name": "Hindi (हिंदी)", "target": "en"},
            {"code": "mr", "name": "Marathi (मराठी)", "target": "en"}
        ],
        "framework": "Qwen2.5-3B + LaBSE + IndicTrans2 Architecture",
        "pipeline_stages": 4,
        "kb_entries_count": len(HINDI_KB) + len(MARATHI_KB)
    }

@app.post("/api/translate")
def translate(req: TranslationRequest):
    if not req.text or not req.text.strip():
        raise HTTPException(status_code=400, detail="Input text cannot be empty.")
    
    lang = req.lang.lower().strip()
    if lang not in ["hi", "mr", "hindi", "marathi"]:
        lang = "hi"
    if lang == "hindi":
        lang = "hi"
    elif lang == "marathi":
        lang = "mr"

    result = translate_sentence(req.text, lang=lang, use_context=req.use_context)
    return result

@app.get("/api/examples")
def get_examples(lang: str = "all"):
    hi_examples = [
        {
            "id": f"hi_{i}",
            "text": item["input"],
            "category": item["category"],
            "expression": item["expression"],
            "intended_meaning": item["intended_meaning"],
            "proposed": item["proposed"],
            "baseline": item["baseline"],
            "explanation": item["explanation"],
            "lang": "hi"
        }
        for i, item in enumerate(HINDI_MAPPINGS)
    ]
    
    mr_examples = [
        {
            "id": f"mr_{i}",
            "text": item["input"],
            "category": item["category"],
            "expression": item["expression"],
            "intended_meaning": item["intended_meaning"],
            "proposed": item["proposed"],
            "baseline": item["baseline"],
            "explanation": item["explanation"],
            "lang": "mr"
        }
        for i, item in enumerate(MARATHI_MAPPINGS)
    ]

    if lang == "hi":
        return {"examples": hi_examples}
    elif lang == "mr":
        return {"examples": mr_examples}
    return {
        "hindi": hi_examples,
        "marathi": mr_examples
    }

@app.get("/api/kb")
def get_knowledge_base():
    return {
        "hindi": HINDI_KB,
        "marathi": MARATHI_KB
    }

@app.get("/api/metrics")
def get_metrics():
    return {
        "benchmarks": BENCHMARK_METRICS,
        "ablation_study": ABLATION_STUDY
    }

# Serve frontend directory
frontend_dir = Path(__file__).parent.parent / "frontend"
if frontend_dir.exists():
    app.mount("/static", StaticFiles(directory=str(frontend_dir)), name="static")

    @app.get("/")
    def serve_index():
        index_file = frontend_dir / "index.html"
        if index_file.exists():
            return FileResponse(index_file)
        return {"message": "Frontend index.html not found yet."}

if __name__ == "__main__":
    import uvicorn
    print("Starting Context-Guided Translation Server on http://localhost:8000 ...")
    uvicorn.run("app:app", host="127.0.0.1", port=8000, reload=True)
