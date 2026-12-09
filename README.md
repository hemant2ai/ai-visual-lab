# ai-visual-lab

[![CI](https://github.com/hemant2ai/ai-visual-lab/actions/workflows/ci.yml/badge.svg)](https://github.com/hemant2ai/ai-visual-lab/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)

> **Interactive Workbench:** https://hemant2ai.github.io/ai-visual-lab/

**Learn the entire modern AI stack visually from one place** — from vectors and backpropagation to tokenization, self-attention, LoRA fine-tuning, KV-cache VRAM sizing, RAG chunking, and AI agent loops.

---

## Why This Exists (Product & Learning Design)

Most AI learning repos fail for one of two reasons: they are either **passive link dumps** (you read and forget) or **heavy framework tutorials** (500 lines of PyTorch hide the core idea). **ai-visual-lab** solves this by pairing:
1. **7 Interactive Visual Stages (`index.html`)** — Every stage explains the **Intuition**, **Business/Product Impact** (cost, latency, VRAM, hallucinations), and **Common Misconception** alongside a live browser simulator.
2. **8 Runnable Python Notebooks (`notebooks/`)** — Self-contained NumPy/Matplotlib notebooks with *"Predict before you run"* prompts.
3. **15 Curated External Explainers** — Mapped directly inside the portal for deeper visual study.

## 9-Stage Visual Learning, Exam & Career Roadmap

| Stage | Concept | Live Visual Lab | Python Notebook |
| :--- | :--- | :--- | :--- |
| **1** | Vectors, Cosine & Gradient Descent | 2D Vector + Loss Curve | `01_dot_product_and_cosine.ipynb`, `03_gradient_descent.ipynb` |
| **2** | Neural Nets & Backprop | Dying ReLU & Chain Rule | `04_backpropagation_2layer.ipynb` |
| **3** | BPE Tokenization & Cost | Live Subword Cost Calculator | — |
| **4** | Transformers & Attention | `Q·Kᵀ` Causal Mask Heatmap | `05_self_attention_qk.ipynb` |
| **5** | Training & LoRA Fine-Tuning | LoRA Rank Parameter Savings | `07_lora_and_finetuning.ipynb` |
| **6** | Inference, Sampling & VRAM | Softmax + KV-Cache Calculator | `02_softmax_and_temperature.ipynb`, `06_kv_cache_and_vram.ipynb` |
| **7** | RAG, Agents & Evals | Chunk Overlap + ReAct Stepper | `08_rag_chunking_and_retrieval.ipynb` |
| **8** | Classical ML & Exam Metrics | Confusion Matrix + Bias–Variance U-Curve | `ai_labs.py` (`classification_metrics`) |
| **9** | Job Interviews & Capstones | Top AI Interview Q&As + 3 Capstone Blueprints | — |

## Known Limits

- Interactive labs and notebooks use simplified toy dimensions (2–4D vectors, 4-token attention, character-level RAG chunks, GQA-8 VRAM approximation) to make core AI mechanisms transparent rather than to benchmark production models.

## Local Setup & Tests

```bash
pip install -r requirements.txt
python -m unittest discover -s tests -v
```
