# hallucination-detection-engine

> **Claim-Level Groundedness & Numeric Fabrication Verifier** — Part of Rayees Yousuf's AI Evaluation, Agentic AI & Software Engineering Portfolio.

[![Category](https://img.shields.io/badge/Category-LLM%20Evaluation%20and%20AI%20Training-0EA5E9?style=flat-square)](https://rayeesyousufgenai.github.io/rayees-ai-engineering-portfolio/)
[![Stack](https://img.shields.io/badge/Stack-Python-339933?style=flat-square)](#technology-stack)
[![Tests](https://img.shields.io/badge/Tests-3%2F3%20Passing-10B981?style=flat-square)](#testing)
[![License: MIT](https://img.shields.io/badge/License-MIT-F59E0B?style=flat-square)](LICENSE)

## 1. Problem & Relevance
Splits responses into atomic sentence claims, aligns them against source chunks, and flags unsupported statements as well as numeric mismatches (e.g. fabricated timings or quantities).

**Who uses this:** Fact-checkers, RAG engineers, and LLM evaluators.  
**Target Role Alignment:** `LLM Evaluator / Fact-Checker`

## 2. Key Features
- **Zero-Dependency Core:** Runs completely offline without paid API keys or external SaaS dependencies.
- **Deterministic & Reproducible:** Clear pass/fail criteria and structured JSON/dict outputs suitable for CI gates.
- **Automated Verification:** Includes unit/integration tests and GitHub Actions CI (`ci.yml`).
- **Transparent Provenance:** Built for reproducible evaluation and clearly separates synthetic fixtures from human-authored ground truth.

## 3. Architecture
```text
Input / Fixture  ──▶  Core Engine (src/hallucination_engine/__init__.py, src/hallucination_engine/__pycache__/__init__.cpython-313.pyc, src/hallucination_engine/__pycache__/cli.cpython-313.pyc, src/hallucination_engine/__pycache__/detector.cpython-313.pyc, src/hallucination_engine/cli.py, src/hallucination_engine/detector.py)  ──▶  Structured Output (ClaimAudit(SUPPORTED | NUMERIC_MISMATCH | UNSUPPORTED))
                             │
                             ▼
                    Automated Tests (tests/__pycache__/test_detector.cpython-313.pyc, tests/test_detector.py)
```

## 4. Technology Stack
- **Language / Runtime:** Python (Python 3.10+ Standard Library)
- **Testing:** `unittest` / `pytest`-compatible
- **CI/CD:** GitHub Actions (`.github/workflows/ci.yml`)

## 5. Installation & Quick Start
```bash
git clone https://github.com/RayeesYousufGenAi/hallucination-detection-engine.git
cd hallucination-detection-engine
```

### Usage
```bash
python3 -m hallucination_engine.cli --input data/sample_cases.json
```
Expected output structure: `ClaimAudit(SUPPORTED | NUMERIC_MISMATCH | UNSUPPORTED)`.

## 6. Testing
Run the full automated test suite locally:
```bash
PYTHONPATH=src python3 -m unittest discover -s tests -v
```
Verified status: **3/3 tests passing** (`0` failures).

## 7. Known Limitations
- Uses deterministic baseline heuristics so benchmarks run offline and reproducibly without paid LLM inference costs.
- Should be paired with domain-expert human review when deploying to high-stakes production workflows.

## 8. Security & Privacy
- Never commit API keys, credentials, or confidential data; see [SECURITY.md](SECURITY.md).
- All included fixtures are synthetic or isolated educational test cases.

## 9. Roadmap
- Add optional live LLM/Ollama adapter alongside the deterministic baseline.
- Expand benchmark fixture coverage and export HTML/Markdown summary reports.

## 10. License & Maintainer
- **License:** [MIT](LICENSE)
- **Maintainer:** **Rayees Yousuf** — [GitHub](https://github.com/RayeesYousufGenAi) • [LinkedIn](https://linkedin.com/in/rayeesyousuf) • [Portfolio](https://rayeesyousuf.is-a.dev)
- *Disclosure:* Engineered with AI-assisted development workflows and verified via automated test execution.
