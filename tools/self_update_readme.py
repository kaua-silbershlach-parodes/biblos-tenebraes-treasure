#!/usr/bin/env python3
"""The engine decides its own README numbers from live measurement.

Measures the corpus, the chunk total, the dump size and the engine
test result, then rewrites the matching numbers in README.md. Every
decision is printed: changed, or already true.
"""
import glob
import json
import os
import re
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def measure():
    corpus = json.load(open(os.path.join(ROOT, "corpus.json")))
    chunks = 0
    for path in glob.glob(os.path.join(ROOT, "data", "*_chunks.json")):
        chunks += len(json.load(open(path)))
    dump = os.path.join(ROOT, "data", "techniques.dmp")
    head = open(dump, "rb").read(200)
    if head.startswith(b"version https://git-lfs.github.com"):
        m = re.search(rb"size (\d+)", head)
        dump_size = int(m.group(1))
    else:
        dump_size = os.path.getsize(dump)
    test = subprocess.run(
        [sys.executable, os.path.join(ROOT, "tests", "run_engine_test.py")],
        capture_output=True, text=True)
    tm = re.search(r"(\d+)/(\d+) top-1", test.stdout)
    passed, total = (int(tm.group(1)), int(tm.group(2))) if tm else (0, 0)
    return len(corpus), chunks, dump_size, passed, total


def main():
    techniques, chunks, dump_size, passed, total = measure()
    readme_path = os.path.join(ROOT, "README.md")
    text = open(readme_path, encoding="utf-8").read()
    decisions = []
    swaps = [
        (r"Eleven books are in: \d+ techniques\.",
         f"Eleven books are in: {techniques} techniques."),
        (r"`techniques` \(all \d+ derived technique cards\)",
         f"`techniques` (all {techniques} derived technique cards)"),
        (r"\*\*all eleven books converted\*\*: [\d,]+ sentence-level chunks",
         f"**all eleven books converted**: {chunks:,} sentence-level chunks"),
        (r"The dump is stored with Git LFS \([\d,]+ bytes\)",
         f"The dump is stored with Git LFS ({dump_size:,} bytes)"),
        (r"Local engine: \d+/\d+ known questions",
         f"Local engine: {passed}/{total} known questions"),
        (r"import restores all \d+ technique rows and all\s+[\d,]+ book chunks",
         f"import restores all {techniques} technique rows and all\n  {chunks:,} book chunks"),
    ]
    for pattern, replacement in swaps:
        new = re.sub(pattern, replacement, text)
        decisions.append("changed" if new != text else "already true")
        text = new
    open(readme_path, "w", encoding="utf-8").write(text)
    print(f"measured: {techniques} techniques, {chunks:,} chunks, "
          f"dump {dump_size:,} bytes, engine {passed}/{total}")
    for i, d in enumerate(decisions, 1):
        print(f"decision {i}: {d}")


if __name__ == "__main__":
    main()
