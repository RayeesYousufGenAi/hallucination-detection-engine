# Hallucination Detection Engine

Claim-level groundedness verifier that decomposes LLM responses into atomic claims, aligns them against source chunks, and flags unsupported statements and numeric fabrications.

## Quick Start
```bash
PYTHONPATH=src python3 -m unittest discover -s tests -v
PYTHONPATH=src python3 -m hallucination_engine.cli --input data/sample_cases.json
```

## Maintainer
- **Rayees Yousuf** — [GitHub](https://github.com/RayeesYousufGenAi) • [LinkedIn](https://linkedin.com/in/rayeesyousuf) • [Portfolio](https://rayeesyousuf.is-a.dev)
- License: MIT
