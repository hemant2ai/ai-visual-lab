# Lesson Contribution Template (`data/curriculum.json`)

Every module in `data/curriculum.json` must include all fields below:

```json
{
  "id": "m19",
  "title": "Module 19: Short Descriptive Title",
  "outcomes": [
    "Measurable learning outcome 1",
    "Measurable learning outcome 2"
  ],
  "simple": "Plain-English intuition for someone with zero background (2-3 sentences).",
  "technical": "Formal mathematical or systems explanation with exact assumptions (2-3 sentences).",
  "real_world": "Concrete production use case.",
  "mistake": "One common misconception or engineering pitfall.",
  "notebook": "notebooks/00_python_numpy_pandas_ml.ipynb"
}
```

Before opening a PR, run `python -m unittest discover -s tests -v`.
