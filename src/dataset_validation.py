"""Validate an annotation dataset stored as JSON Lines.

Sample portfolio code by Victor Chinonso Chukwuma.
Standard library only. Works on synthetic / anonymized data;
never put confidential client or patient data in a public repo.

Usage:
    python src/dataset_validation.py examples/sample_annotations.jsonl
"""

from __future__ import annotations

import json
import sys
from collections import Counter
from pathlib import Path

REQUIRED_FIELDS = ("id", "text", "label", "annotator")
ALLOWED_LABELS = {"positive", "negative", "neutral", "unclear"}


def load_jsonl(path: str | Path) -> list[dict]:
    rows = []
    for line_no, line in enumerate(Path(path).read_text(encoding="utf-8").splitlines(), 1):
        if not line.strip():
            continue
        try:
            rows.append(json.loads(line))
        except json.JSONDecodeError as exc:
            raise ValueError(f"Line {line_no}: invalid JSON ({exc.msg})") from exc
    return rows


def validate_rows(rows: list[dict]) -> list[str]:
    """Return a list of human-readable problems; empty means valid."""
    problems: list[str] = []
    seen_ids: set[str] = set()
    seen_texts: dict[str, str] = {}
    for i, row in enumerate(rows, 1):
        for field in REQUIRED_FIELDS:
            if field not in row or row[field] in ("", None):
                problems.append(f"Row {i}: missing or empty field '{field}'")
        row_id = str(row.get("id", ""))
        if row_id in seen_ids:
            problems.append(f"Row {i}: duplicate id '{row_id}'")
        seen_ids.add(row_id)
        text = str(row.get("text", "")).strip().lower()
        if text and text in seen_texts and seen_texts[text] != row_id:
            problems.append(f"Row {i}: duplicate text (first seen at id {seen_texts[text]})")
        seen_texts.setdefault(text, row_id)
        label = row.get("label")
        if label is not None and label not in ALLOWED_LABELS:
            problems.append(f"Row {i}: label '{label}' not in {sorted(ALLOWED_LABELS)}")
    return problems


def label_distribution(rows: list[dict]) -> Counter:
    return Counter(row.get("label", "<missing>") for row in rows)


def main(argv: list[str]) -> int:
    if len(argv) != 2:
        print(__doc__)
        return 2
    rows = load_jsonl(argv[1])
    problems = validate_rows(rows)
    print(f"Rows: {len(rows)}")
    print(f"Label distribution: {dict(label_distribution(rows))}")
    if problems:
        print(f"\n{len(problems)} problem(s):")
        for problem in problems:
            print(f"  - {problem}")
        return 1
    print("Dataset is valid.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
