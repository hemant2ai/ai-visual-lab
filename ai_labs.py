"""Pure-Python reference math for ai-visual-lab interactive labs and notebooks."""

from __future__ import annotations

import math


def dot_product(a: list[float], b: list[float]) -> float:
    if len(a) != len(b):
        raise ValueError("Vectors must have equal length")
    return sum(x * y for x, y in zip(a, b))


def cosine_similarity(a: list[float], b: list[float]) -> float:
    norm_a = math.sqrt(sum(x * x for x in a))
    norm_b = math.sqrt(sum(y * y for y in b))
    if norm_a == 0.0 or norm_b == 0.0:
        return 0.0
    return dot_product(a, b) / (norm_a * norm_b)


def softmax(logits: list[float], temperature: float = 1.0) -> list[float]:
    if temperature <= 0:
        raise ValueError("Temperature must be positive")
    scaled = [z / temperature for z in logits]
    m = max(scaled)
    exps = [math.exp(z - m) for z in scaled]
    total = sum(exps)
    return [e / total for e in exps]


def gradient_descent_quadratic(start_w: float, lr: float, steps: int) -> list[dict[str, float]]:
    """Trace gradient descent on L(w) = w^2 (dL/dw = 2w)."""
    w = float(start_w)
    trace: list[dict[str, float]] = []
    for step in range(steps + 1):
        loss = w * w
        grad = 2.0 * w
        trace.append({"step": step, "w": round(w, 6), "loss": round(loss, 6), "grad": round(grad, 6)})
        w = w - lr * grad
    return trace


def estimate_vram_gb(
    params_billions: float,
    bits_per_weight: int,
    context_len: int,
    n_layers: int = 32,
    n_kv_heads: int = 8,
    head_dim: int = 128,
) -> dict[str, float]:
    """Estimate model weights + FP16 KV-cache memory in GB (1 GB = 1e9 bytes)."""
    weights_gb = (params_billions * 1e9 * (bits_per_weight / 8.0)) / 1e9
    # 2 tensors (K and V) * 2 bytes (FP16) * n_layers * n_kv_heads * head_dim * context_len
    kv_bytes = 2 * 2 * n_layers * n_kv_heads * head_dim * context_len
    kv_gb = kv_bytes / 1e9
    return {
        "weights_gb": round(weights_gb, 2),
        "kv_cache_gb": round(kv_gb, 2),
        "total_gb": round(weights_gb + kv_gb, 2),
    }
