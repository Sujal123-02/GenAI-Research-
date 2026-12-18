# Evaluation Data and Benchmark Metrics from Research Paper
# Context-Guided Semantic Alignment for Indic-to-English Translation

BENCHMARK_METRICS = {
    "hindi": {
        "dataset_size": 84,
        "categories": {
            "idiom": 28,
            "sarcasm": 14,
            "irony": 12,
            "figurative": 10,
            "contrastive_literal": 20
        },
        "baseline_indictrans2": {
            "bleu": 24.3,
            "chrf": 46.8,
            "bertscore": 0.742,
            "comet": 0.612,
            "idiom_accuracy": "14.3%"
        },
        "qwen_direct": {
            "bleu": 28.7,
            "chrf": 51.2,
            "bertscore": 0.795,
            "comet": 0.688,
            "idiom_accuracy": "46.4%"
        },
        "proposed_context_guided": {
            "bleu": 41.8,
            "chrf": 68.4,
            "bertscore": 0.897,
            "comet": 0.845,
            "idiom_accuracy": "92.8%"
        }
    },
    "marathi": {
        "dataset_size": 86,
        "categories": {
            "idiom": 29,
            "sarcasm": 14,
            "irony": 12,
            "figurative": 11,
            "contrastive_literal": 20
        },
        "baseline_indictrans2": {
            "bleu": 22.9,
            "chrf": 44.5,
            "bertscore": 0.731,
            "comet": 0.598,
            "idiom_accuracy": "13.8%"
        },
        "qwen_direct": {
            "bleu": 27.4,
            "chrf": 49.8,
            "bertscore": 0.782,
            "comet": 0.672,
            "idiom_accuracy": "44.8%"
        },
        "proposed_context_guided": {
            "bleu": 40.5,
            "chrf": 67.1,
            "bertscore": 0.889,
            "comet": 0.838,
            "idiom_accuracy": "93.1%"
        }
    }
}

ABLATION_STUDY = [
    {
        "config": "E1: Baseline IndicTrans2",
        "description": "Zero-shot pretrained IndicTrans2 (Indic-En) without semantic conditioning",
        "bleu_hi": 24.3,
        "bleu_mr": 22.9,
        "idiom_acc": "14.1%",
        "failure_mode": "Literal translation of figurative tokens (e.g. nose cutting)"
    },
    {
        "config": "E2: Pretrained Qwen2.5-3B Direct",
        "description": "General-purpose instruction LLM direct zero-shot translation",
        "bleu_hi": 28.7,
        "bleu_mr": 27.4,
        "idiom_acc": "45.6%",
        "failure_mode": "Inconsistent formatting, hallucinations on long Devanagari sentences"
    },
    {
        "config": "E3: LoRA-Finetuned IndicTrans2 Only",
        "description": "Domain-adapted sequence model without structured context conditioning",
        "bleu_hi": 31.4,
        "bleu_mr": 29.8,
        "idiom_acc": "53.2%",
        "failure_mode": "Overfits to frequent idioms; struggles with unseen figurative expressions"
    },
    {
        "config": "E4: Context-Disambiguated + IndicTrans2",
        "description": "Prefix injection of Qwen2.5-3B disambiguated intent tags",
        "bleu_hi": 37.2,
        "bleu_mr": 36.1,
        "idiom_acc": "78.4%",
        "failure_mode": "Good paraphrasing, but occasional mismatch with natural English idiomatic equivalents"
    },
    {
        "config": "E5: Full Proposed Architecture (Disambiguation + LaBSE KB + Conditioned Trans)",
        "description": "4-Stage cascaded pipeline with dense semantic alignment and meaning preservation",
        "bleu_hi": 41.8,
        "bleu_mr": 40.5,
        "idiom_acc": "92.9%",
        "failure_mode": "Optimal performance across both seen and unseen idioms"
    }
]
