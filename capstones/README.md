# Capstone Portfolio Builder & Evaluation Rubrics

Build progressively harder projects and publish each one on GitHub with a `README.md`, `tests/`, and measurable results.

---

## Project 1 (Beginner) — Tabular ML Predictor + Error Analysis
- **Track**: AI/ML Engineer, Data Scientist
- **Stack**: Python, Pandas, scikit-learn, Matplotlib
- **Deliverables**:
  - Clean data pipeline with `train_test_split` (no target leakage)
  - Baseline model (`LogisticRegression`) vs tree model (`RandomForestClassifier`)
  - Confusion Matrix + Precision / Recall / F1 report + top 5 failure examples
- **Pass Rubric**: Test F1 documented, reproducible `requirements.txt`, zero data leakage.

## Project 2 (Intermediate) — Evaluated RAG Q&A Assistant
- **Track**: GenAI Engineer, LLM App Developer
- **Stack**: Python, Embeddings, Vector Store (Chroma/FAISS), Reranker, LLM API
- **Deliverables**:
  - Document chunking with overlap + source citation metadata
  - Retrieval evaluation script (`eval_rag.py`) with 30+ test Q&A pairs
  - Measured `Recall@3` and groundedness/hallucination rate
- **Pass Rubric**: Every answer cites source chunk IDs; eval score reported in `README.md`.

## Project 3 (Advanced) — Tool-Calling Agent with Tests & Cost Logging
- **Track**: GenAI Engineer, AI Product & Automation
- **Stack**: Python, Structured JSON Tool Calling, `unittest`, Latency/Token Logger
- **Deliverables**:
  - Bounded agent loop (`max_steps` stop condition) + retry/fallback handling
  - Deterministic unit tests mocking external APIs
  - Cost-per-run and latency summary logged per trace
- **Pass Rubric**: Passes CI on GitHub Actions; handles malformed tool args gracefully.
