"""Adversarial fault injection against the engine's own boundaries.

Book 15 turned on the engine: destruction as deliberate attack.
Each attack tries to break a boundary; the boundary must refuse.
"""

import os
import sys

import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)

import db_engine  # noqa: E402
import engine  # noqa: E402


def main():
    failures = 0

    def check(name, held):
        nonlocal failures
        failures += 0 if held else 1
        print(f"{'HELD' if held else 'BROKE'} {name}")

    check("empty intention refused", engine.intake("   ", 3) is False)
    check("top 0 refused", engine.intake("q", 0) is False)
    check("top 16 refused", engine.intake("q", 16) is False)
    check("top 15 admitted", engine.intake("q", 15) is True)
    check("unregistered book refused", engine.route(99) is None)
    check("registered book admitted", engine.route(15) is not None)
    check("NaN scores refused", engine.judge(np.array([np.nan, 0.5]), 1) is None)
    check("empty scores refused", engine.judge(np.array([]), 1) is None)
    check("None scores refused", engine.judge(None, 1) is None)
    check("infinite scores refused", engine.judge(np.array([np.inf]), 1) is None)

    check("db tier strong at 0.85", db_engine.evidence_tier(0.85) == "strong")
    check("db tier weak at 0.30", db_engine.evidence_tier(0.30) == "weak")

    # Book 16's Eye Versus Heart: the tier edges themselves are
    # measured, so deduced labels never drift from direct proof.
    check("engine tier edge 0.80 strong", engine.evidence_tier(0.80) == "strong")
    check("engine tier edge 0.50 moderate", engine.evidence_tier(0.50) == "moderate")
    check("engine tier edge 0.499 weak", engine.evidence_tier(0.499) == "weak")
    check("db tier edge 0.80 strong", db_engine.evidence_tier(0.80) == "strong")
    check("db tier edge 0.50 moderate", db_engine.evidence_tier(0.50) == "moderate")
    check("db tier edge 0.499 weak", db_engine.evidence_tier(0.499) == "weak")

    # Book 18's Sovereign Other Side: the database engine governs
    # itself, yet both sovereign sides name the same score alike.
    for sample in (0.90, 0.60, 0.20):
        check(f"tier agreement at {sample}",
              engine.evidence_tier(sample) == db_engine.evidence_tier(sample))

    # Book 19's Five-Stage Structure: intake, route, read, judge,
    # and report stand as five named stages of the engine.
    stages = all(hasattr(engine, name) for name in
                 ("intake", "route", "judge", "evidence_tier", "main"))
    check("five stages stand", stages)

    # Book 20's Recognize Your Errors: a non-text intention is an
    # error the intake recognizes and refuses, never answers.
    check("intake refuses non-text intention", engine.intake(None, 3) is False)

    # Book 21's Most Delude Themselves: a zero score is named weak
    # by both engines, never dressed as a finding.
    check("engine zero is weak", engine.evidence_tier(0.0) == "weak")
    check("db zero is weak", db_engine.evidence_tier(0.0) == "weak")

    # Book 22's Judged Individually: the newest book routes on its
    # own audit, and an unregistered book is refused on its own.
    check("book 22 routes", engine.route(22) is not None)
    check("book 99 refused", engine.route(99) is None)

    # Book 23's Prayer With Translation: every card of the newest
    # book stands beside its original chunks, never alone.
    import json as _json
    _corpus = _json.load(open(engine.ROOT + "/corpus.json"))
    _b23 = [c for c in _corpus if c["book"] == 23]
    check("book 23 cards stand beside originals",
          bool(_b23) and all(c["provenance"]["chunks"] for c in _b23))

    # Book 24's Zones Cannot Overlap: the two newest books hold
    # distinct territories, never the same path.
    check("book routes do not overlap", engine.route(24) != engine.route(23))

    # Batch 1 (Books 25-34): every batch book routes on its own
    # audit, and the next unregistered book is refused.
    check("batch books 25-34 route", all(engine.route(n) is not None for n in range(25, 35)))
    check("book 35 refused", engine.route(35) is None)

    total = 31
    print(f"{total - failures}/{total} boundaries held")
    return 1 if failures else 0


if __name__ == "__main__":
    raise SystemExit(main())
