# Contributing to AI Visual Lab

Thank you for helping make AI education visual, accurate, and accessible!

## How You Can Contribute
- **Add or improve a lesson:** Edit `data/curriculum.json` (both `simple` and `technical` explanations).
- **Add a visualisation:** Add a modular simulator in `js/visuals.js` and wire it in `index.html`.
- **Add assessments:** Add questions with full explanations to `data/assessments.json`.
- **Add projects or career pathways:** Edit `data/projects.json`, `data/careers.json`, or `capstones/README.md`.
- **Correct technical inaccuracies:** Open an issue using the **Content / Technical Correction** template.

## Local Verification
Before opening a pull request, run:
```bash
python -m unittest discover -s tests -v
```
