"""Generate 8 self-contained, runnable Jupyter notebooks covering the full AI stack."""

from __future__ import annotations

import json
from pathlib import Path

NB_DIR = Path(__file__).resolve().parent.parent / "notebooks"


def _md(text: str) -> dict:
    return {
        "cell_type": "markdown",
        "metadata": {},
        "source": [line + "\n" for line in text.strip().splitlines()],
    }


def _code(text: str) -> dict:
    return {
        "cell_type": "code",
        "execution_count": None,
        "metadata": {},
        "outputs": [],
        "source": [line + "\n" for line in text.strip().splitlines()],
    }


def make_notebook(cells: list[dict]) -> dict:
    return {
        "cells": cells,
        "metadata": {
            "kernelspec": {"display_name": "Python 3", "language": "python", "name": "python3"},
            "language_info": {"name": "python", "version": "3.11"},
        },
        "nbformat": 4,
        "nbformat_minor": 5,
    }


NOTEBOOKS = {
    "00_python_numpy_pandas_ml.ipynb": [
        _md("# 00 — Python, NumPy, Pandas & scikit-learn Quickstart\n\n## Predict (before running)\nWhy must we fit the scaler (`StandardScaler`) ONLY on `X_train` and never on `X_test`?"),
        _code(
            "import numpy as np\n"
            "# Minimal train/test split & linear model without leakage\n"
            "X = np.array([[1.0], [2.0], [3.0], [4.0], [5.0], [6.0]])\n"
            "y = np.array([2.1, 4.0, 5.9, 8.2, 9.8, 12.1])\n"
            "X_train, X_test = X[:4], X[4:]\n"
            "y_train, y_test = y[:4], y[4:]\n"
            "mean, std = X_train.mean(), X_train.std()\n"
            "X_train_s = (X_train - mean) / std\n"
            "X_test_s = (X_test - mean) / std\n"
            "w = float((X_train_s.ravel() @ y_train) / (X_train_s.ravel() @ X_train_s.ravel()))\n"
            "b = float(y_train.mean())\n"
            "preds = w * X_test_s.ravel() + b\n"
            "print('Test predictions:', np.round(preds, 2), 'Actual:', y_test)"
        ),
        _md("## Next Step\n- Try the same pipeline with `scikit-learn`: `LogisticRegression` and `classification_report`."),
    ],
    "01_dot_product_and_cosine.ipynb": [
        _md("# 01 — Dot Product & Cosine Similarity\n\n## Predict (before running)\nIf two vectors point in **opposite** directions (180 degrees apart), what will their cosine similarity be?"),
        _code(
            "import numpy as np\n"
            "import matplotlib.pyplot as plt\n\n"
            "a = np.array([2.0, 1.0])\n"
            "for deg in [0, 45, 90, 135, 180]:\n"
            "    rad = np.deg2rad(deg)\n"
            "    b = np.array([np.cos(rad), np.sin(rad)]) * 2.0\n"
            "    dot = float(np.dot(a, b))\n"
            "    cos = dot / (np.linalg.norm(a) * np.linalg.norm(b))\n"
            "    print(f'angle={deg:3d} deg -> dot={dot:+.3f}, cosine={cos:+.3f}')\n\n"
            "fig, ax = plt.subplots(figsize=(5, 5))\n"
            "ax.quiver(0, 0, a[0], a[1], angles='xy', scale_units='xy', scale=1, color='tab:blue', label='Vector A')\n"
            "b_ortho = np.array([-a[1], a[0]])\n"
            "ax.quiver(0, 0, b_ortho[0], b_ortho[1], angles='xy', scale_units='xy', scale=1, color='tab:orange', label='Orthogonal B (dot=0)')\n"
            "ax.set_xlim(-3, 3); ax.set_ylim(-3, 3); ax.grid(True); ax.legend(); ax.set_title('Dot Product & Orthogonality')\n"
            "plt.show()"
        ),
        _md("## Compare with\n- [Seeing Theory](https://seeing-theory.brown.edu/) & [Apple Embedding Atlas](https://apple.github.io/embedding-atlas/)"),
    ],
    "02_softmax_and_temperature.ipynb": [
        _md("# 02 — Softmax, Temperature, Top-K & Top-P\n\n## Predict (before running)\nAs temperature drops from `2.0` down to `0.2`, does the output distribution become **flatter** or **sharper**?"),
        _code(
            "import numpy as np\n"
            "import matplotlib.pyplot as plt\n\n"
            "logits = np.array([2.5, 1.2, 0.4, -0.5])\n"
            "tokens = ['cat', 'dog', 'bird', 'fish']\n\n"
            "def softmax(z, T=1.0):\n"
            "    s = (z - np.max(z)) / T\n"
            "    e = np.exp(s)\n"
            "    return e / np.sum(e)\n\n"
            "fig, axes = plt.subplots(1, 3, figsize=(11, 3.5), sharey=True)\n"
            "for ax, T in zip(axes, [2.0, 1.0, 0.2]):\n"
            "    probs = softmax(logits, T)\n"
            "    ax.bar(tokens, probs, color='tab:green')\n"
            "    ax.set_title(f'Temperature T = {T}')\n"
            "    ax.set_ylim(0, 1.05)\n"
            "plt.tight_layout(); plt.show()"
        ),
        _md("## Compare with\n- [Transformer Explainer](https://poloclub.github.io/transformer-explainer/)"),
    ],
    "03_gradient_descent.ipynb": [
        _md("# 03 — Gradient Descent & Learning Rate\n\n## Predict (before running)\nFor `L(w) = w^2`, what happens when learning rate `lr = 1.03`?"),
        _code(
            "import numpy as np\n"
            "import matplotlib.pyplot as plt\n\n"
            "def run_gd(start=4.0, lr=0.2, steps=12):\n"
            "    w = start\n"
            "    ws = [w]\n"
            "    for _ in range(steps):\n"
            "        w = w - lr * (2 * w)\n"
            "        ws.append(w)\n"
            "    return np.array(ws)\n\n"
            "x = np.linspace(-5, 5, 200)\n"
            "fig, axes = plt.subplots(1, 2, figsize=(10, 4))\n"
            "for ax, lr, title in [(axes[0], 0.15, 'Converging (lr=0.15)'), (axes[1], 1.03, 'Diverging (lr=1.03)')]:\n"
            "    ws = run_gd(lr=lr)\n"
            "    ax.plot(x, x**2, color='gray', alpha=0.6)\n"
            "    ax.plot(ws, ws**2, 'o-', color='tab:red')\n"
            "    ax.set_title(title); ax.grid(True)\n"
            "plt.tight_layout(); plt.show()"
        ),
        _md("## Compare with\n- [TensorFlow Playground](https://playground.tensorflow.org/)"),
    ],
    "04_backpropagation_2layer.ipynb": [
        _md("# 04 — Backpropagation Through a 2-Layer Network\n\n## Predict (before running)\nWhy does the gradient of Layer 1 weights depend on the weights of Layer 2?"),
        _code(
            "import numpy as np\n\n"
            "x = np.array([[1.0, -0.5]])\n"
            "y_true = np.array([[1.0]])\n"
            "W1 = np.array([[0.6, -0.3], [0.2, 0.8]])\n"
            "W2 = np.array([[0.7], [-0.4]])\n\n"
            "z1 = x @ W1\n"
            "a1 = np.maximum(0, z1)\n"
            "y_pred = a1 @ W2\n"
            "loss = 0.5 * float((y_pred - y_true) ** 2)\n\n"
            "dL_dy = y_pred - y_true\n"
            "dL_dW2 = a1.T @ dL_dy\n"
            "dL_da1 = dL_dy @ W2.T\n"
            "dL_dz1 = dL_da1 * (z1 > 0)\n"
            "dL_dW1 = x.T @ dL_dz1\n"
            "print(f'loss={loss:.4f}')\n"
            "print('dL_dW2:\\n', dL_dW2)\n"
            "print('dL_dW1:\\n', dL_dW1)"
        ),
        _md("## Compare with\n- [3Blue1Brown Neural Networks](https://www.3blue1brown.com/topics/neural-networks)"),
    ],
    "05_self_attention_qk.ipynb": [
        _md("# 05 — Self-Attention (Q·Kᵀ → Softmax → V)\n\n## Predict (before running)\nIf we apply a **causal mask** (blocking future tokens), what happens to the upper triangle of the attention matrix?"),
        _code(
            "import numpy as np\n"
            "import matplotlib.pyplot as plt\n\n"
            "tokens = ['The', 'cat', 'sat', 'down']\n"
            "np.random.seed(7)\n"
            "d_k = 4\n"
            "Q, K, V = np.random.randn(4, d_k), np.random.randn(4, d_k), np.random.randn(4, d_k)\n"
            "scores = (Q @ K.T) / np.sqrt(d_k)\n"
            "mask = np.triu(np.ones((4, 4)) * -1e9, k=1)\n"
            "masked_scores = scores + mask\n"
            "weights = np.exp(masked_scores - np.max(masked_scores, axis=-1, keepdims=True))\n"
            "weights /= weights.sum(axis=-1, keepdims=True)\n\n"
            "plt.imshow(weights, cmap='viridis')\n"
            "plt.xticks(range(4), tokens); plt.yticks(range(4), tokens)\n"
            "plt.colorbar(label='Attention Weight'); plt.title('Causal Self-Attention Weights')\n"
            "plt.show()"
        ),
        _md("## Compare with\n- [The Illustrated Transformer](https://jalammar.github.io/illustrated-transformer/)\n- [Sebastian Raschka: Attention Variants](https://magazine.sebastianraschka.com/p/visual-attention-variants)"),
    ],
    "06_kv_cache_and_vram.ipynb": [
        _md("# 06 — KV-Cache Growth & GPU VRAM Sizing\n\n## Predict (before running)\nIf you double the context length from `8k` to `16k`, does the **KV-Cache** double even though model weights stay constant?"),
        _code(
            "import matplotlib.pyplot as plt\n\n"
            "contexts = [2048, 4096, 8192, 16384, 32768, 65536]\n"
            "weights_gb = 14.0  # 7B @ FP16\n"
            "kv_gbs = [(2 * 2 * 32 * 8 * 128 * c) / 1e9 for c in contexts]\n"
            "for c, kv in zip(contexts, kv_gbs):\n"
            "    print(f'ctx={c:6d} -> weights={weights_gb:.1f} GB, kv_cache={kv:.2f} GB, total={weights_gb+kv:.2f} GB')\n\n"
            "plt.plot(contexts, [weights_gb + k for k in kv_gbs], 'o-', label='Total VRAM (7B FP16)')\n"
            "plt.plot(contexts, kv_gbs, 's--', label='KV-Cache Only')\n"
            "plt.xlabel('Context Tokens'); plt.ylabel('GB'); plt.grid(True); plt.legend(); plt.show()"
        ),
        _md("## Compare with\n- [Modular LLM Inference Handbook](https://handbook.modular.com/)"),
    ],
    "07_lora_and_finetuning.ipynb": [
        _md("# 07 — LoRA (Low-Rank Adaptation) Parameter Savings\n\n## Predict (before running)\nInstead of updating a `4096 × 4096` weight matrix (`16.7M` params), how many params does a rank `r = 8` LoRA adapter (`A: 4096×8`, `B: 8×4096`) train?"),
        _code(
            "d = 4096\n"
            "full_params = d * d\n"
            "for r in [4, 8, 16, 32]:\n"
            "    lora_params = 2 * d * r\n"
            "    ratio = (lora_params / full_params) * 100\n"
            "    print(f'rank={r:2d} -> lora={lora_params:,} vs full={full_params:,} ({ratio:.3f}%)')"
        ),
    ],
    "08_rag_chunking_and_retrieval.ipynb": [
        _md("# 08 — RAG Chunking & Keyword/Overlap Retrieval\n\n## Predict (before running)\nIf a key fact sits right at a chunk boundary and `overlap = 0`, what can happen during retrieval?"),
        _code(
            "doc = ('RBI requires Payment Aggregators to maintain an escrow account with a scheduled commercial bank. '\n"
            "       'Settlement timelines must follow T+1 rules and KYC checks apply to all onboarded merchants.')\n\n"
            "def chunk(text, size=80, overlap=20):\n"
            "    out, i = [], 0\n"
            "    while i < len(text):\n"
            "        out.append(text[i:i+size])\n"
            "        if i + size >= len(text): break\n"
            "        i += size - overlap\n"
            "    return out\n\n"
            "for idx, c in enumerate(chunk(doc, 80, 20), 1):\n"
            "    print(f'Chunk {idx}: {c!r}')"
        ),
        _md("## Compare with\n- [RAG Chunking & Overlap](https://hemant2ai.github.io/ai-visual-lab/)"),
    ],
    "09_pytorch_and_hf_quickstart.ipynb": [
        _md("# 09 — PyTorch Training Loop & Hugging Face Pattern\n\n## Predict (before running)\nWhat happens if you forget `optimizer.zero_grad()` inside a PyTorch training loop?"),
        _code(
            "# Conceptual PyTorch training loop structure (install torch to execute)\n"
            "PYTORCH_TEMPLATE = '''\n"
            "import torch, torch.nn as nn\n"
            "model = nn.Sequential(nn.Linear(4, 16), nn.ReLU(), nn.Linear(16, 1))\n"
            "opt = torch.optim.AdamW(model.parameters(), lr=1e-3)\n"
            "loss_fn = nn.MSELoss()\n"
            "for epoch in range(20):\n"
            "    opt.zero_grad()\n"
            "    loss = loss_fn(model(X_batch), y_batch)\n"
            "    loss.backward()\n"
            "    opt.step()\n"
            "'''\n"
            "print(PYTORCH_TEMPLATE)"
        ),
    ],
}


def main() -> None:
    NB_DIR.mkdir(parents=True, exist_ok=True)
    for fname, cells in NOTEBOOKS.items():
        nb = make_notebook(cells)
        (NB_DIR / fname).write_text(json.dumps(nb, indent=2), encoding="utf-8")
    print(f"Generated {len(NOTEBOOKS)} notebooks in {NB_DIR}")


if __name__ == "__main__":
    main()
