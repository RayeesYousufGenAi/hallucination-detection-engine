# Interview Preparation — `hallucination-detection-engine`

- **Category:** LLM Evaluation and AI Training
- **Target Role:** LLM Evaluator / Fact-Checker
- **Architecture:** Claim decomposition, lexical overlap, and numeric consistency checks.
- **Key Design Decision:** Checking numeric tokens separately from general word overlap so fabricated numbers (e.g. 90s vs 30s) are caught immediately.
- **Testing & Quality:** Automated unit/integration tests run offline without paid API keys (`3/3` passing).
- **Limitations:** Baseline deterministic heuristics are designed for reproducible benchmarking and should be paired with human expert review in production.
- **Common Interview Question:** *How would you extend `hallucination-detection-engine` for production scale?* Add persistent storage (PostgreSQL), async worker queues, configurable rubric weights, and human-in-the-loop audit logs.
