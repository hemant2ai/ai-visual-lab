# ai-visual-lab

[![CI](https://github.com/hemant2ai/ai-visual-lab/actions/workflows/ci.yml/badge.svg)](https://github.com/hemant2ai/ai-visual-lab/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)

> **Interactive Workbench:** https://hemant2ai.github.io/ai-visual-lab/

**Understand AI. Experiment with AI. Build with AI. Grow with AI.**  
A progressive **6-stage visual learning platform** taking learners from zero background to Classical ML, Deep Learning, LLMs, Production AI Apps, and Career Readiness.

---

## 6-Stage Progressive Learning Path

| Stage | Level | What You Learn & Experiment With |
| :--- | :--- | :--- |
| **Stage 1 — AI Foundations** | Beginner | AI vs ML vs DL vs GenAI, Vectors, Dot Product & Cosine Similarity |
| **Stage 2 — Python & Classical ML** | Core | Python/NumPy/Pandas/SQL, Train/Val/Test, Linear Regression, K-Means, Confusion Matrix, Bias–Variance |
| **Stage 3 — Deep Learning** | Neural Nets | Gradient Descent, Backpropagation & Chain Rule, Dying ReLU, PyTorch |
| **Stage 4 — Generative AI & LLMs** | Modern AI | BPE Tokenization, Self-Attention (`Q·Kᵀ`), Pretraining / SFT / RLHF-DPO, LoRA, Sampling & 4-bit Weight VRAM |
| **Stage 5 — Building Real AI Apps** | Production | RAG (chunking, retrieval quality, reranking, citations), ReAct Tool-Calling Agents, Evals |
| **Stage 6 — Career & Upskilling** | Job-Ready | Personalised Path Generator, 5 AI Career Role Maps, Interview Drills, Foundations/Modern/Emerging tracker |

## Four Pillars

1. **Understand** — Visual explanations from first principles with accurate technical boundaries.
2. **Experiment** — Live browser `<canvas>` simulators and *"Solve It"* challenges.
3. **Build** — 8 runnable Python/NumPy notebooks (`notebooks/01`–`08`) with *"Predict before you run"* prompts.
4. **Grow** — Role-specific career paths, interview Q&As, and continuous upskilling guidance.

## Known Limits

- Interactive simulators use small toy dimensions (2–4D vectors, 4-token attention, GQA-8 VRAM approximation) to make mechanisms transparent rather than benchmark production workloads.

## Local Setup & Tests

```bash
pip install -r requirements.txt
python -m unittest discover -s tests -v
```
