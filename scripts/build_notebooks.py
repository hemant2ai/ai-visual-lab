"""Generate 5 self-contained, runnable Jupyter notebooks with Predict-Before-Run cells."""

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
    "01_dot_product_and_cosine.ipynb": [
        _md("# 01 — Dot Product & Cosine Similarity\n\n## Predict (before running)\nIf two vectors point in **opposite** directions (180 degrees apart), what will their cosine similarity be?"),
        _code(
            "import numpy as np\n"
            "import matplotlib.pyplot as plt\n\n"
            "a = np.array([2.0, 1.0])\n"
            "angles_deg = [0, 45, 90, 135, 180]\n"
            "for deg in angles_deg:\n"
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
        _md("## Try changing\n- Change `a = np.array([10.0, 0.0])` — notice `dot` grows 5x while `cosine` stays unchanged.\n- **Compare with:** [Seeing Theory](https://seeing-theory.brown.edu/) & [Apple Embedding Atlas](https://apple.github.io/embedding-atlas/)"),
    ],
    "02_softmax_and_temperature.ipynb": [
        _md("# 02 — Softmax & Temperature Scaling\n\n## Predict (before running)\nAs temperature drops from `2.0` down to `0.1`, does the output distribution become **flatter** or **sharper**?"),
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
        _md("## Try changing\n- Set `T = 0.01` (near greedy argmax) vs `T = 5.0` (near uniform).\n- **Compare with:** [Transformer Explainer](https://poloclub.github.io/transformer-explainer/)"),
    ],
    "03_gradient_descent.ipynb": [
        _md("# 03 — Gradient Descent & Learning Rate\n\n## Predict (before running)\nFor `L(w) = w^2`, what happens when learning rate `lr = 1.05`?"),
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
        _md("## Try changing\n- Test `lr = 0.5` (jumps straight to `0` in 1 step!) vs `lr = 0.9` (oscillates before settling).\n- **Compare with:** [TensorFlow Playground](https://playground.tensorflow.org/)"),
    ],
    "04_backpropagation_2layer.ipynb": [
        _md("# 04 — Backpropagation Through a 2-Layer Network\n\n## Predict (before running)\nWhy does the gradient of Layer 1 weights depend on the weights of Layer 2?"),
        _code(
            "import numpy as np\n\n"
            "np.random.seed(42)\n"
            "x = np.array([[1.0, -0.5]])\n"
            "y_true = np.array([[1.0]])\n"
            "W1 = np.array([[0.6, -0.3], [0.2, 0.8]])\n"
            "W2 = np.array([[0.7], [-0.4]])\n\n"
            "# Forward pass\n"
            "z1 = x @ W1\n"
            "a1 = np.maximum(0, z1)  # ReLU\n"
            "y_pred = a1 @ W2\n"
            "loss = 0.5 * float((y_pred - y_true) ** 2)\n\n"
            "# Backward pass\n"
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
            "Q = np.random.randn(4, d_k)\n"
            "K = np.random.randn(4, d_k)\n"
            "V = np.random.randn(4, d_k)\n\n"
            "scores = (Q @ K.T) / np.sqrt(d_k)\n"
            "mask = np.triu(np.ones((4, 4)) * -1e9, k=1)\n"
            "masked_scores = scores + mask\n"
            "weights = np.exp(masked_scores - np.max(masked_scores, axis=-1, keepdims=True))\n"
            "weights /= weights.sum(axis=-1, keepdims=True)\n"
            "out = weights @ V\n\n"
            "plt.imshow(weights, cmap='viridis')\n"
            "plt.xticks(range(4), tokens); plt.yticks(range(4), tokens)\n"
            "plt.colorbar(label='Attention Weight'); plt.title('Causal Self-Attention Weights')\n"
            "plt.show()"
        ),
        _md("## Compare with\n- [The Illustrated Transformer](https://jalammar.github.io/illustrated-transformer/)\n- [Sebastian Raschka: Attention Variants](https://magazine.sebastianraschka.com/p/visual-attention-variants)"),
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
