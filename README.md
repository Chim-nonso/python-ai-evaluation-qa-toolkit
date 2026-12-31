# Python AI Evaluation & QA Toolkit

**Author:** Victor Chinonso Chukwuma · AI Evaluation & QA Specialist · Jos, Nigeria

Small, standard-library-only Python scripts that mirror the checks I run in AI evaluation and annotation QA work. All sample data is synthetic — no confidential, client, platform, or patient material.

## What's inside

| File | What it does |
|---|---|
| [`src/dataset_validation.py`](src/dataset_validation.py) | Validates a JSONL annotation dataset: required fields, allowed labels, duplicate IDs, duplicate texts, label distribution |
| [`src/annotation_qa.py`](src/annotation_qa.py) | Inter-rater agreement: percent agreement, Cohen's kappa, disagreement lists for adjudication, deterministic QA sampling |
| [`src/rubric_scoring.py`](src/rubric_scoring.py) | Weighted LLM rubric scoring (instruction-following, factual accuracy, completeness, tone, safety) with safety as a gate criterion |
| [`src/prompt_testing.py`](src/prompt_testing.py) | Prompt test cases with deterministic response checkers (required/forbidden phrases, word limits, JSON validity) and prompt-injection pattern flagging |
| [`examples/sample_annotations.jsonl`](examples/sample_annotations.jsonl) | Synthetic labelled examples used by the validator and tests |
| [`tests/test_toolkit.py`](tests/test_toolkit.py) | `unittest` suite covering all four modules |

## Run it

```bash
# Validate the sample dataset
python src/dataset_validation.py examples/sample_annotations.jsonl

# Agreement / rubric / prompt-testing demos
python src/annotation_qa.py
python src/rubric_scoring.py
python src/prompt_testing.py

# Tests (from repo root)
python -m unittest discover -s tests -v
```

Requires Python 3.10+. No third-party packages, no API keys — the prompt-testing checkers grade a response string you supply, so the same cases work with any model or a human baseline.

## Design notes

- **Safety gates quality:** in `rubric_scoring.py`, a fluent response that fails the safety criterion cannot pass overall.
- **Deterministic QA sampling:** the same seed always returns the same sample, so QA reviews are reproducible.
- **Data vs. instruction:** `flag_injection()` treats instruction-like text in untrusted content as a pattern to flag for review, not as a command.

---

*Part of Victor's AI evaluation portfolio. Platform experience: Turing · iMerit · TELUS Digital · Appen · Mercor. Connect on [LinkedIn](https://www.linkedin.com/in/victor-chukwuma-143141449/) · [GitHub profile](https://github.com/Chim-nonso).*
