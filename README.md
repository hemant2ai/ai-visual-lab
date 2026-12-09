# ai-visual-lab

[![CI](https://github.com/hemant2ai/ai-visual-lab/actions/workflows/ci.yml/badge.svg)](https://github.com/hemant2ai/ai-visual-lab/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)

> **Interactive Browser Workbench:** https://hemant2ai.github.io/ai-visual-lab/

**Learn AI visually from one place without writing boilerplate first.** Play with 5 interactive browser labs (`Dot Product & Cosine`, `Softmax & Temperature`, `Gradient Descent`, `Self-Attention Matrix`, `KV-Cache & VRAM`), run 5 self-contained Jupyter notebooks with *"Predict before you run"* prompts, and jump directly to 15 of the internet's best visual AI explainers.

---

## Why This Exists

Curated link lists don't build intuition, and jumping straight into 500-line PyTorch repos hides the core math. **ai-visual-lab** pairs immediate browser-native experiments with short, runnable Python notebooks so you can test predictions, tweak parameters, and see why AI mechanisms behave the way they do.

## What's Inside

1. **Interactive Browser Workbench (`index.html`)** — Zero-install sliders and live canvases for vectors, temperature scaling, learning-rate divergence, causal self-attention, and GPU VRAM sizing.
2. **5 Runnable Notebooks (`notebooks/`)**:
   - `01_dot_product_and_cosine.ipynb`
   - `02_softmax_and_temperature.ipynb`
   - `03_gradient_descent.ipynb`
   - `04_backpropagation_2layer.ipynb`
   - `05_self_attention_qk.ipynb`
3. **15 Curated Visual Explainers** — Linked directly inside the workbench (3Blue1Brown, Transformer Explainer, Brendan Bycroft, The Illustrated Transformer, TensorFlow Playground, Distill, Sebastian Raschka, Maarten Grootendorst, Modular, Apple Embedding Atlas, Diffusion Explainer, Neuronpedia, Seeing Theory).

## Known Limits

- Interactive labs and notebooks use small toy dimensions (2–4D vectors, 4-token attention, simplified GQA-8 VRAM formula) to make the math transparent rather than to benchmark production models.

## Local Setup

```bash
pip install -r requirements.txt
python -m unittest discover -s tests -v
```
