# Context-Guided Meaning-Preserving Indic Translation Demo

An interactive single-page demonstration interface built with **React** and **FastAPI**, showcasing the research translation models designed in:
1. `Context_Guided_Hindi_English_Translation.ipynb` (Hindi → English)
2. `Context_Guided_Marathi_English_Translation.ipynb` (Marathi → English)

---

## 🌟 Key Capabilities Demonstrated

1. **Meaning-Preserving Translation vs Naive Baseline**:
   - Compares the proposed context-guided model against standard zero-shot literal translation.
   - Accurately translates complex idioms (मुहावरे / म्हणी), sarcasm (व्यंग्य / उपरोध), situational irony (विडंबना), and figurative language.
2. **Interactive 4-Stage Decoupled Pipeline**:
   - **Stage 1**: Devanagari Normalisation (Unicode NFC, zero-width artifact sanitization).
   - **Stage 2**: Contextual Disambiguation Engine (Qwen2.5-3B pragmatic classification & intent extraction).
   - **Stage 3**: Cross-Lingual Semantic Alignment Engine (LaBSE + Bilingual Idiom Knowledge Base ranking).
   - **Stage 4**: Context-Conditioned Synthesis (Conditioned IndicTrans2 translation generation).
3. **Contrastive Literal Pair Discrimination**:
   - Correctly distinguishes between identical words used figuratively vs literally (e.g., *'नाक कटवाना'* = disgraced/lost face vs *'नाक पर चोट'* = physical nose trauma).
4. **Interactive Benchmark & Knowledge Base Explorer**:
   - Browse verified bilingual idiom knowledge bases.
   - View publication-grade benchmark evaluations (BLEU, chrF++, BERTScore, COMET, Idiom Accuracy).

---

## 🚀 How to Run the Demo

### Option 1: Quick Launch (Windows Batch)
Double-click `run_demo.bat` inside the `Project` folder.

### Option 2: Python Command Line
From the terminal, run:
```bash
cd "c:\Users\Study\TY SEM 5\Academics\Gen AI\Gen_AI_Project\Project"
python run_demo.py
```
Then open your web browser at:
👉 **[http://localhost:8000](http://localhost:8000)**

---

## 📂 Project Architecture

```
Project/
├── backend/
│   ├── app.py                # FastAPI server (CORS, REST API & static file serving)
│   ├── pipeline.py           # The exact 4-stage pipeline from the research notebooks
│   ├── knowledge_base.py     # Verified Bilingual Idiom Knowledge Bases (Hindi & Marathi)
│   └── evaluation_data.py    # Benchmark metrics & E1-E5 ablation study datasets
├── frontend/
│   ├── index.html            # React 18 single-page app (React, Tailwind CSS, Lucide)
│   └── styles.css            # Custom typography and styling
├── run_demo.py               # One-click launcher with automatic browser opening
├── run_demo.bat              # Windows batch launcher
└── README.md                 # Documentation
```

---

## 🔬 API Reference

- `POST /api/translate`: Runs the 4-stage translation pipeline.
  - Body: `{ "text": "...", "lang": "hi" | "mr", "use_context": true }`
- `GET /api/examples`: Returns pre-curated test samples across idioms, sarcasm, irony, and figurative categories.
- `GET /api/kb`: Returns the verified bilingual knowledge base entries.
- `GET /api/metrics`: Returns academic benchmark comparisons and ablation studies.
- `GET /api/health`: Health status and model readiness.
