import json
import math
import unittest
from pathlib import Path

from ai_labs import (
    cosine_similarity,
    dot_product,
    estimate_vram_gb,
    gradient_descent_quadratic,
    softmax,
)


class TestAIVisualLab(unittest.TestCase):
    def test_dot_and_cosine(self) -> None:
        self.assertEqual(dot_product([1, 0], [0, 1]), 0)
        self.assertAlmostEqual(cosine_similarity([1, 0], [-1, 0]), -1.0, places=5)
        self.assertAlmostEqual(cosine_similarity([2, 2], [4, 4]), 1.0, places=5)

    def test_softmax_temperature(self) -> None:
        p_warm = softmax([2.0, 1.0, 0.0], temperature=2.0)
        p_cold = softmax([2.0, 1.0, 0.0], temperature=0.2)
        self.assertAlmostEqual(sum(p_warm), 1.0, places=6)
        self.assertAlmostEqual(sum(p_cold), 1.0, places=6)
        self.assertGreater(p_cold[0], p_warm[0])

    def test_gradient_descent_converges_vs_diverges(self) -> None:
        conv = gradient_descent_quadratic(4.0, lr=0.2, steps=10)
        div = gradient_descent_quadratic(4.0, lr=1.1, steps=5)
        self.assertLess(conv[-1]["loss"], conv[0]["loss"])
        self.assertGreater(div[-1]["loss"], div[0]["loss"])

    def test_vram_estimator(self) -> None:
        res = estimate_vram_gb(params_billions=7.0, bits_per_weight=4, context_len=8192)
        self.assertAlmostEqual(res["weights_gb"], 3.5, places=2)
        self.assertGreater(res["total_gb"], res["weights_gb"])

    def test_notebooks_valid_nbformat(self) -> None:
        nb_dir = Path(__file__).resolve().parent.parent / "notebooks"
        files = sorted(nb_dir.glob("*.ipynb"))
        self.assertEqual(len(files), 5)
        for f in files:
            nb = json.loads(f.read_text(encoding="utf-8"))
            self.assertEqual(nb["nbformat"], 4)
            self.assertGreaterEqual(len(nb["cells"]), 3)


if __name__ == "__main__":
    unittest.main()
