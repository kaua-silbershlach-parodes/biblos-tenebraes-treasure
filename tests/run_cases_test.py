#!/usr/bin/env python3
"""Three case tests: every case binds real technique cards and real pages."""
import json
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def check(path, corpus_ids):
    data = json.load(open(os.path.join(ROOT, path), encoding="utf-8"))
    failures = []
    for case in data["cases"]:
        for tid in case.get("techniques", []):
            if tid not in corpus_ids:
                failures.append(f"{case['name']}: unknown technique {tid}")
        book_pages = data["book_pages"].get(str(case["book"]))
        if book_pages is None:
            failures.append(f"{case['name']}: book {case['book']} not registered")
            continue
        for page in case.get("pages", []):
            if page < 1 or page > book_pages:
                failures.append(f"{case['name']}: page {page} outside 1..{book_pages}")
    return len(data["cases"]), failures


def main():
    corpus = json.load(open(os.path.join(ROOT, "corpus.json"), encoding="utf-8"))
    corpus_ids = {c["id"] for c in corpus}
    total_failures = 0
    for name in ("illuminati_cases.json", "maconaria_cases.json", "skull_cases.json"):
        count, failures = check(os.path.join("data", name), corpus_ids)
        total_failures += len(failures)
        status = "PASS" if not failures else "FAIL"
        print(f"{name}: {count} cases checked — {status}")
        for failure in failures:
            print(f"  {failure}")
    print(f"cases: {3 - (1 if total_failures else 0)}/3 files pass" if total_failures else "cases: 3/3 files pass")
    return 1 if total_failures else 0


if __name__ == "__main__":
    sys.exit(main())
