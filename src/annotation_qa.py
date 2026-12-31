"""Annotation QA helpers: inter-rater agreement and QA sampling.

Sample portfolio code by Victor Chinonso Chukwuma. Stdlib only.
"""

from __future__ import annotations

import random
from collections import Counter


def percent_agreement(a: list[str], b: list[str]) -> float:
    if len(a) != len(b) or not a:
        raise ValueError("Label lists must be non-empty and the same length")
    return sum(x == y for x, y in zip(a, b)) / len(a)


def cohens_kappa(a: list[str], b: list[str]) -> float:
    """Cohen's kappa for two annotators labelling the same items."""
    if len(a) != len(b) or not a:
        raise ValueError("Label lists must be non-empty and the same length")
    n = len(a)
    observed = percent_agreement(a, b)
    count_a, count_b = Counter(a), Counter(b)
    expected = sum((count_a[label] / n) * (count_b[label] / n)
                   for label in set(count_a) | set(count_b))
    if expected == 1.0:
        return 1.0
    return (observed - expected) / (1 - expected)


def disagreements(ids: list[str], a: list[str], b: list[str]) -> list[dict]:
    """Rows where annotators differ, for adjudication review."""
    return [{"id": i, "annotator_a": x, "annotator_b": y}
            for i, x, y in zip(ids, a, b) if x != y]


def qa_sample(rows: list[dict], fraction: float = 0.1, seed: int = 42) -> list[dict]:
    """Deterministic random QA sample (same seed = same sample)."""
    if not 0 < fraction <= 1:
        raise ValueError("fraction must be in (0, 1]")
    k = max(1, round(len(rows) * fraction)) if rows else 0
    return random.Random(seed).sample(rows, k)


if __name__ == "__main__":
    a = ["positive", "negative", "neutral", "positive", "unclear"]
    b = ["positive", "negative", "positive", "positive", "unclear"]
    print(f"Agreement: {percent_agreement(a, b):.0%}")
    print(f"Cohen's kappa: {cohens_kappa(a, b):.3f}")
    print("Disagreements:", disagreements([str(i) for i in range(len(a))], a, b))
