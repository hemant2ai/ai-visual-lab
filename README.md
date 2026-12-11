# ai-visual-lab

[![CI](https://github.com/hemant2ai/ai-visual-lab/actions/workflows/ci.yml/badge.svg)](https://github.com/hemant2ai/ai-visual-lab/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)

> **Live Visual Lab:** https://hemant2ai.github.io/ai-visual-lab/

**The Zero-Install Visual Intuition Lab for AI.**  
Play with Vectors, Confusion Matrices, RL Grid-World, Backprop, BPE Tokenization, Self-Attention, LoRA, 4-bit VRAM, and RAG in your browser in 15 minutes—*before* setting up heavy multi-language dev environments.

---

## Why Use `ai-visual-lab`?

- **2-Second Browser Start:** No `uv`, `pnpm`, `rustc`, `CUDA`, or paid API keys required.
- **Interactive `<canvas>` Intuition:** Drag a learning rate past `1.0` to watch Gradient Descent explode, trigger Dying ReLU live, or see `99%` Accuracy hide `0%` Recall.
- **Fast On-Ramp to Deep Courses:** Once the intuition clicks, jump straight into code-heavy courses like [AI Engineering From Scratch](https://github.com/rohitg00/ai-engineering-from-scratch) or Karpathy's [Zero to Hero](https://karpathy.ai/zero-to-hero.html) (linked in our Resources tab).

## 6-Stage Learning Path + Interactive Visuals

| Stage | Level | Interactive Visuals & Concepts |
| :--- | :--- | :--- |
| **1 — AI Foundations** | Beginner | AI vs ML vs DL vs GenAI, Vectors, Dot Product & Cosine Similarity |
| **2 — Classical ML** | Core | Confusion Matrix (`Precision/Recall/F1`), Bias–Variance U-Curve, Linear Regression, K-Means, RL Grid-World |
| **3 — Deep Learning** | Neural Nets | Gradient Descent Loss Curve, 2-Layer Backprop & Dying ReLU Network |
| **4 — GenAI & LLMs** | Modern AI | BPE Subword Tokenizer, `Q·Kᵀ` Self-Attention Heatmap, Prompt Lab, LoRA Adapters, 4-bit Weight VRAM |
| **5 — Real AI Apps** | Production | RAG Chunking & Overlap Simulator, ReAct Tool-Calling Loops, Evals |
| **6 — Career & Upskilling** | Job-Ready | Personalised Path Generator, 6 Role Skill Maps, 12-Question Assessment, AI Updates |

## Known Limits & Contributing

- Simulators use simplified toy dimensions (2–4D vectors, 4-token attention, character-level chunks) to make mechanisms transparent rather than benchmark production workloads.
- Want to add a module or visual? Follow [`LESSON_TEMPLATE.md`](LESSON_TEMPLATE.md) and [`CONTRIBUTING.md`](CONTRIBUTING.md).

## Local Tests

```bash
python -m unittest discover -s tests -v
```
