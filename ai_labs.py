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


def top_k_top_p_filter(probs: list[float], top_k: int = 0, top_p: float = 1.0) -> list[float]:
    """Apply top-k and nucleus (top-p) filtering and renormalize probabilities."""
    indexed = sorted(enumerate(probs), key=lambda x: x[1], reverse=True)
    if top_k > 0:
        indexed = indexed[:top_k]
    kept: list[tuple[int, float]] = []
    cum = 0.0
    for idx, p in indexed:
        kept.append((idx, p))
        cum += p
        if cum >= top_p:
            break
    out = [0.0] * len(probs)
    total = sum(p for _, p in kept) or 1.0
    for idx, p in kept:
        out[idx] = p / total
    return out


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
    kv_bytes = 2 * 2 * n_layers * n_kv_heads * head_dim * context_len
    kv_gb = kv_bytes / 1e9
    return {
        "weights_gb": round(weights_gb, 2),
        "kv_cache_gb": round(kv_gb, 2),
        "total_gb": round(weights_gb + kv_gb, 2),
    }


def lora_trainable_params(
    hidden_dim: int,
    n_layers: int,
    rank: int,
    adapted_projections: int = 4,
    base_params_billions: float = 7.0,
) -> dict[str, float]:
    """Compute LoRA adapter parameter count and % of base model."""
    # Each adapted matrix d x d gets A (d x r) + B (r x d) = 2 * d * r
    per_layer = adapted_projections * 2 * hidden_dim * rank
    total_lora = per_layer * n_layers
    pct = (total_lora / (base_params_billions * 1e9)) * 100.0
    return {
        "lora_params": total_lora,
        "lora_millions": round(total_lora / 1e6, 2),
        "pct_of_base": round(pct, 4),
    }


def rag_chunk_text(text: str, chunk_size: int = 120, overlap: int = 20) -> list[str]:
    """Split text into overlapping character chunks for RAG retrieval visualization."""
    if chunk_size <= overlap:
        raise ValueError("chunk_size must exceed overlap")
    chunks: list[str] = []
    start = 0
    while start < len(text):
        end = min(len(text), start + chunk_size)
        chunks.append(text[start:end])
        if end == len(text):
            break
        start += chunk_size - overlap
    return chunks


def classification_metrics(tp: int, fp: int, fn: int, tn: int) -> dict[str, float]:
    """Compute Accuracy, Precision, Recall, and F1 from confusion matrix counts."""
    total = tp + fp + fn + tn
    accuracy = (tp + tn) / total if total else 0.0
    precision = tp / (tp + fp) if (tp + fp) else 0.0
    recall = tp / (tp + fn) if (tp + fn) else 0.0
    f1 = (2 * precision * recall / (precision + recall)) if (precision + recall) else 0.0
    return {
        "accuracy": round(accuracy, 4),
        "precision": round(precision, 4),
        "recall": round(recall, 4),
        "f1": round(f1, 4),
    }
