# Generative-AI-Research

# Bridging Literal Translation Bias using Context Guided Semantic Grounding for Hindi and Marathi Figurative Language

[![Python 3.10+](https://img.shields.io/badge/python-3.10+-blue.svg)](https://www.python.org/downloads/)
[![PyTorch 2.0+](https://img.shields.io/badge/PyTorch-2.0+-ee4c2c.svg)](https://pytorch.org/)
[![HuggingFace](https://img.shields.io/badge/%F0%9F%A4%97-Transformers-orange.svg)](https://huggingface.co/)
[![Target Hardware](https://img.shields.io/badge/Hardware-T4%20GPU%20(15GB)-green.svg)](https://colab.research.google.com/)

An academic research implementation and experimental benchmark for **context-aware, meaning-preserving Hindi-to-English machine translation**, specifically targeting idiomatic expressions (मुहावरे), figurative language, and multiword metaphors.

---

## 1. System Architecture

The framework decouples translation into a **4-stage cascaded pipeline**:

```
[Hindi Input Sentence]
          │
          ▼
┌────────────────────────────────────────────────────────┐
│  Component C: Contextual Interpretation (Qwen2.5-3B)   │
│  - Identifies multiword expressions & spans            │
│  - Discriminated: Literal vs. Figurative vs. Idiomatic │
│  - Synthesizes intended meaning & Hindi paraphrase     │
│  - Emits JSON-schema validated semantic payload        │
└──────────────────────────┬─────────────────────────────┘
                           │
                           ▼
┌────────────────────────────────────────────────────────┐
│  Component D: Semantic Alignment Engine (LaBSE + KB)   │
│  - Multilingual dense vector similarity (Cosine)       │
│  - Verified Bilingual Idiom Knowledge Base (80+ pairs) │
│  - Context-aware candidate ranking (Recall@K, MRR)     │
│  - Dynamic selection: English idiom vs. paraphrase     │
└──────────────────────────┬─────────────────────────────┘
                           │
                           ▼
┌────────────────────────────────────────────────────────┐
│  Component E & F: Context-Enriched IndicTrans2         │
│  - Conditioned on: Source + Meaning + Paraphrase +      │
│    Aligned Candidate Target                            │
│  - LoRA/PEFT Parameter-Efficient Fine-Tuning           │
│  - Strict gradient clipping (norm 1.0) & Cosine LR     │
└──────────────────────────┬─────────────────────────────┘
                           │
                           ▼
              [Final English Translation]
```

---

## 2. Experimental Configurations (E1–E6)

| ID | System Configuration | Research Objective / Purpose |
|:---|:---------------------|:-----------------------------|
| **E1** | Original Pretrained IndicTrans2 | Zero-shot baseline without context enrichment. |
| **E2** | Pretrained Qwen2.5-3B-Instruct (Direct) | General-purpose instruction LLM translation baseline. |
| **E3** | Standard Fine-Tuned IndicTrans2 | Isolates benefit of domain adaptation without context conditioning. |
| **E4** | Context-Guided Fine-Tuned IndicTrans2 | Tests impact of prepended semantic interpretation tokens. |
| **E5** | Context-Guided IndicTrans2 + Semantic Alignment | Full cascaded system with LaBSE candidate grounding. |
| **E6** | Complete Architecture (+ Reward Optimization) | Evaluates optional idiom-specific reward guidance. |

---

## 3. Evaluation Framework

- **Standard Translation Metrics**: SacreBLEU, chrF++, BERTScore, COMET (`Unbabel/wmt22-comet-da`).
- **Idiom-Specific Metrics**:
  - Literal vs. Figurative Classification Accuracy
  - Idiom Preservation Accuracy
  - Intended-Meaning Preservation (Semantic BERTScore)
  - Semantic Alignment Recall@K ($K \in \{1, 3, 5\}$) and Mean Reciprocal Rank (MRR)
- **Generalization Benchmark**:
  - Seen Idioms (in training distribution)
  - Unseen Idioms (Held-out zero-shot split with zero expression leakage)
  - Contrastive Pairs (Literal vs. Figurative usage of identical multiword phrases)

---

## 4. Deliverable Structure

The primary deliverable is **`Context_Guided_Hindi_English_Translation.ipynb`**, containing **156 executable cells across 40 strictly numbered sections**:

- **01–05**: Project Overview, Literature Review (5 papers analyzed), Proposed Architecture, Dependencies, Hardware Detection & Reproducibility.
- **06–12**: Dataset Selection & Ingestion (IIT Bombay, Samanantar, Custom 80+ Idiom Benchmark), EDA Visualizations, Devanagari Preprocessing & Unicode Normalization, Annotation Schema, Leakage-Resistant Expression Splitting.
- **13–20**: Multi-Model Tokenization, Pretrained Qwen Loading (4-bit NF4 Quantization), Contextual Interpretation Engine, Schema Validation & Fallbacks, Idiom Knowledge Base Construction, LaBSE Loading, Dense Semantic Retrieval & Candidate Ranking, IndicTrans2 Loading.
- **21–28**: Baselines E1 & E2, Context-Enriched Input Conditioning Design, LoRA Fine-Tuning Setup, Training Loop with Dynamic Gradient Tracking, Training Diagnostics (Loss, Overfitting Checks, Gradient Norms), Early Stopping, Best-Model Restoration, End-to-End Pipeline.
- **29–40**: Standard & Task-Specific Evaluation Metrics, Experimental Comparisons E1–E6, 5-Way Ablation Studies, Zero-Shot Unseen Idiom Generalization, 10-Category Error Analysis, Publication-Grade Visualizations, Final Research Discussion, Limitations, Future Scope, Conclusion, Reproducibility Manifest, Interactive Inference Demonstration.

---

## 5. Execution Instructions (Google Colab / Local GPU)

1. Open Google Colab: [colab.research.google.com](https://colab.research.google.com/).
2. Select **Runtime** → **Change runtime type** → **Hardware accelerator: T4 GPU** (or A100 / L4).
3. Upload `Context_Guided_Hindi_English_Translation.ipynb`.
4. Run all cells sequentially (**Runtime** → **Run all**). All dependency installations, dataset downloads, fallbacks, model caches, and visualizations are self-contained.
