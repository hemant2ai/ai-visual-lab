import json
import unittest
from pathlib import Path

from ai_labs import (
    classification_metrics,
    cosine_similarity,
    dot_product,
    estimate_vram_gb,
    gradient_descent_quadratic,
    lora_trainable_params,
    rag_chunk_text,
    softmax,
    top_k_top_p_filter,
)


class TestAIVisualLab(unittest.TestCase):
    def test_dot_and_cosine(self) -> None:
        self.assertEqual(dot_product([1, 0], [0, 1]), 0)
        self.assertAlmostEqual(cosine_similarity([1, 0], [-1, 0]), -1.0, places=5)
        self.assertAlmostEqual(cosine_similarity([2, 2], [4, 4]), 1.0, places=5)

    def test_softmax_and_sampling(self) -> None:
        p_warm = softmax([2.0, 1.0, 0.0], temperature=2.0)
        p_cold = softmax([2.0, 1.0, 0.0], temperature=0.2)
        self.assertAlmostEqual(sum(p_warm), 1.0, places=6)
        self.assertAlmostEqual(sum(p_cold), 1.0, places=6)
        self.assertGreater(p_cold[0], p_warm[0])

        filtered = top_k_top_p_filter([0.6, 0.25, 0.1, 0.05], top_k=2, top_p=0.9)
        self.assertEqual(filtered[2], 0.0)
        self.assertAlmostEqual(sum(filtered), 1.0, places=6)

    def test_gradient_descent_converges_vs_diverges(self) -> None:
        conv = gradient_descent_quadratic(4.0, lr=0.2, steps=10)
        div = gradient_descent_quadratic(4.0, lr=1.1, steps=5)
        self.assertLess(conv[-1]["loss"], conv[0]["loss"])
        self.assertGreater(div[-1]["loss"], div[0]["loss"])

    def test_vram_and_lora(self) -> None:
        res = estimate_vram_gb(params_billions=7.0, bits_per_weight=4, context_len=8192)
        self.assertAlmostEqual(res["weights_gb"], 3.5, places=2)
        self.assertGreater(res["total_gb"], res["weights_gb"])

        lora = lora_trainable_params(hidden_dim=4096, n_layers=32, rank=8)
        self.assertLess(lora["pct_of_base"], 0.2)

    def test_rag_chunking(self) -> None:
        chunks = rag_chunk_text("A" * 200, chunk_size=100, overlap=20)
        self.assertEqual(len(chunks), 3)

    def test_classification_metrics(self) -> None:
        m = classification_metrics(tp=80, fp=20, fn=10, tn=90)
        self.assertAlmostEqual(m["accuracy"], 0.85, places=4)
        self.assertAlmostEqual(m["precision"], 0.8, places=4)
        self.assertAlmostEqual(m["recall"], 0.8889, places=4)
        self.assertGreater(m["f1"], 0.84)

    def test_notebooks_valid_nbformat(self) -> None:
        nb_dir = Path(__file__).resolve().parent.parent / "notebooks"
        files = sorted(nb_dir.glob("*.ipynb"))
        self.assertEqual(len(files), 10)
        for f in files:
            nb = json.loads(f.read_text(encoding="utf-8"))
            self.assertEqual(nb["nbformat"], 4)
            self.assertGreaterEqual(len(nb["cells"]), 2)

    def test_data_schemas_and_modular_assets(self) -> None:
        root = Path(__file__).resolve().parent.parent
        curriculum = json.loads((root / "data" / "curriculum.json").read_text(encoding="utf-8"))
        self.assertEqual(len(curriculum["stages"]), 6)
        assessments = json.loads((root / "data" / "assessments.json").read_text(encoding="utf-8"))
        self.assertGreaterEqual(len(assessments["questions"]), 6)
        careers = json.loads((root / "data" / "careers.json").read_text(encoding="utf-8"))
        self.assertEqual(len(careers["pathways"]), 6)
        projects = json.loads((root / "data" / "projects.json").read_text(encoding="utf-8"))
        self.assertGreaterEqual(len(projects["projects"]), 6)
        resources = json.loads((root / "data" / "resources.json").read_text(encoding="utf-8"))
        self.assertGreaterEqual(len(resources["resources"]), 12)
        for rel in ("css/styles.css", "js/state.js", "js/visuals.js", "js/app.js", "CONTRIBUTING.md", "CODE_OF_CONDUCT.md"):
            self.assertTrue((root / rel).exists(), f"Missing {rel}")


if __name__ == "__main__":
    unittest.main()
