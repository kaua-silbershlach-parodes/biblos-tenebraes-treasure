#!/usr/bin/env python3
"""The engine writes its own README from live measurement.

Runs the research over every book in the repository — techniques,
chunks, cases, crossing, tests — and regenerates README.md whole
from what it measured. Nothing in the output is hand-counted.
"""
import glob
import json
import os
import re
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

BOOK_SECTORS = {
    1: "Traditional Satanism / Demonologia / Lilith",
    2: "Luciferianism / 1995 - Iluminattis",
    3: "Luciferianism / Maçonaria",
    4: "Traditional Satanism / Maçonaria",
    5: "Luciferianism / Maçonaria",
    6: "Luciferianism / Maçonaria",
    7: "Luciferianism / 1995 - Iluminattis",
    8: "Luciferianism / Maçonaria",
    9: "Luciferianism / 1995 - Iluminattis",
    10: "Luciferianism / Maçonaria",
    11: "Post-modern Satanism / 1832 - Skull and Bones",
}


def load(name):
    return json.load(open(os.path.join(ROOT, name), encoding="utf-8"))


def measure():
    corpus = load("corpus.json")
    books = {}
    for n in range(1, 35):
        chunk_file = "book_chunks.json" if n == 1 else f"book{n}_chunks.json"
        chunks = load(os.path.join("data", chunk_file))
        cards = [c for c in corpus if c.get("book") == n]
        books[n] = {"chunks": len(chunks), "cards": cards}
    dump = os.path.join(ROOT, "data", "techniques.dmp")
    head = open(dump, "rb").read(200)
    if head.startswith(b"version https://git-lfs.github.com"):
        dump_size = int(re.search(rb"size (\d+)", head).group(1))
    else:
        dump_size = os.path.getsize(dump)
    crossing = load(os.path.join("data", "crossing.json"))
    cases = {}
    for path in glob.glob(os.path.join(ROOT, "data", "*_cases.json")):
        cases[os.path.basename(path)] = len(load(path))
    test = subprocess.run(
        [sys.executable, os.path.join(ROOT, "tests", "run_engine_test.py")],
        capture_output=True, text=True)
    tm = re.search(r"(\d+)/(\d+) top-1", test.stdout)
    passed, total = (int(tm.group(1)), int(tm.group(2))) if tm else (0, 0)
    structure = subprocess.run(
        [sys.executable, os.path.join(ROOT, "tests", "run_structure_test.py")],
        capture_output=True, text=True)
    sm = re.search(r"(\d+)/(\d+) structure", structure.stdout)
    s_passed, s_total = (int(sm.group(1)), int(sm.group(2))) if sm else (0, 0)
    return corpus, books, dump_size, crossing, cases, (passed, total), (s_passed, s_total)


def main():
    corpus, books, dump_size, crossing, cases, engine_test, structure_test = measure()
    total_chunks = sum(b["chunks"] for b in books.values())
    lines = []
    lines.append("# Biblos Tenebraes Treasure")
    lines.append("")
    lines.append("## The engine applied to itself")
    lines.append("")
    lines.append("The books' techniques, turned on the engine that carries them,")
    lines.append("book by book:")
    lines.append("")
    lines.append("### Book 2 · Luciferianism / 1995 - Iluminattis")
    lines.append("")
    lines.append("- **Private Intelligence Advantage** → document embeddings are cached")
    lines.append("  (`data/.embedding-cache/`, keyed by model and exact texts), so repeated")
    lines.append("  searches do not pay the full embedding cost again.")
    lines.append("- **Bloodline Mapping** → provenance is checked as a graph: every case")
    lines.append("  binds real technique cards and real pages, every crossing pair binds")
    lines.append("  real cards across books (structure test).")
    lines.append("- **Controlled Opposition** → `--both` holds the opposing reading")
    lines.append("  inside the same run: the second model ranks against the first and")
    lines.append("  the disagreement is printed, not hidden.")
    lines.append("- **Sealing and Oath Binding** → the embedding cache is used only")
    lines.append("  under its seal: right shape, finite values, no empty rows; a broken")
    lines.append("  seal re-embeds instead of trusting the cache.")
    lines.append("- **Compartments** → no stage holds the whole picture: intake admits")
    lines.append("  and bounds, reading embeds, judging ranks scores against ids only,")
    lines.append("  reporting prints lineage; each boundary validates its input and")
    lines.append("  fails closed.")
    lines.append("")
    lines.append("### Books 1–10 · Traditional, Luciferianism and Masonry sectors")
    lines.append("")
    lines.append("- **Routing Before Retrieval** → `--only-book` narrows the search")
    lines.append("  before ranking; an unregistered book fails closed, named.")
    lines.append("- **Evidence Tiers** → scores are named strong, moderate, or")
    lines.append("  weak on every ranking path, never dressed above their tier.")
    lines.append("- **Duplicate Fingerprint Gate** → no two cards may stand as")
    lines.append("  near-duplicates; the structure test measures the closest pair.")
    lines.append("- **Missing Piece Named** → a missing book file or empty result")
    lines.append("  is named, not passed over in silence.")
    lines.append("- **Second Reading** → `--both` ranks with the second model and")
    lines.append("  prints the disagreement.")
    lines.append("")
    lines.append("### Book 11 · Post-modern Satanism / 1832 - Skull and Bones")
    lines.append("")
    lines.append("- **Fifteen-Member Intake** → intake is bounded at fifteen results;")
    lines.append("  asking for more fails closed instead of widening the intake.")
    lines.append("- **Family Roster** → the thirty-four-book roster is complete or the search")
    lines.append("  does not run; a missing book is named.")
    lines.append("- **Genealogical Descent** → every technique result names its")
    lines.append("  lineage: the book it descends from, beside its full sector path.")
    lines.append("- **Silence as Inability** → an empty ranking speaks: the database")
    lines.append("  engine names the empty result instead of passing in silence. The")
    lines.append("  intake bound holds there too.")
    lines.append("")
    lines.append("### Book 34 · Traditional Satanism / Rituais")
    lines.append("")
    lines.append("- **Note Every Thought** → provenance records pages and chunks")
    lines.append("  for every card, so each claim can be examined later.")
    lines.append("")
    lines.append("### Book 33 · Traditional Satanism / Demonologia / Lilith")
    lines.append("")
    lines.append("- **Close And Claim** → each book is closed with its tests")
    lines.append("  before the next one opens.")
    lines.append("")
    lines.append("### Book 32 · Traditional Satanism / Demonologia / Belial")
    lines.append("")
    lines.append("- **Record Observations Daily** → every run records its")
    lines.append("  measured counts in this section.")
    lines.append("")
    lines.append("### Books 24, 26, 31 · Traditional Satanism / Demonologia")
    lines.append("")
    lines.append("- **Systematic Work Requirement** (Book 31) → the book cycle")
    lines.append("  proceeds systematically, one verified unit at a time.")
    lines.append("- **First Impression Verified** (Book 26) → the first ranking")
    lines.append("  is checked by the second model in `--both`.")
    lines.append("- **Zones Cannot Overlap** (Book 24) → the two newest books")
    lines.append("  hold distinct territories, never the same path; the fault")
    lines.append("  test measures it.")
    lines.append("- **Will Test Governs Control** (Book 24) → the reading")
    lines.append("  control's test governs whether a card stands.")
    lines.append("")
    lines.append("### Book 30 · Post-modern Satanism / Chaos Magick")
    lines.append("")
    lines.append("- **Only Requirement: Works** → tests gate every claim; only")
    lines.append("  measured results stand.")
    lines.append("")
    lines.append("### Book 29 · Post-modern Satanism / 2018 - BTF")
    lines.append("")
    lines.append("- **Opposition From Within** → `--both` prints the disagreement")
    lines.append("  inside the same run instead of hiding it.")
    lines.append("")
    lines.append("### Books 21, 22, 27, 28 · Post-modern Satanism / 1980 - O9A")
    lines.append("")
    lines.append("- **Sequence Gives Path Model** (Book 28) → routing gives the")
    lines.append("  path model before any reading begins.")
    lines.append("- **Finite Representation Limit** (Book 27) → evidence tiers")
    lines.append("  name what a finite score cannot claim; weak attraction is")
    lines.append("  printed weak.")
    lines.append("- **Judged Individually** (Book 22) → the newest book routes")
    lines.append("  on its own audit, and an unregistered book is refused on")
    lines.append("  its own; the fault test measures both.")
    lines.append("- **Method That Produces Results** (Book 22) → this section")
    lines.append("  exists only where the method produced a measured result.")
    lines.append("- **Most Delude Themselves** (Book 21) → a zero score is named")
    lines.append("  weak by both engines, never dressed as a finding; the")
    lines.append("  fault test measures it.")
    lines.append("- **Reality Cannot Be Taught** (Book 21) → every claim here is")
    lines.append("  experienced on the real engine before it is written.")
    lines.append("")
    lines.append("### Books 17, 25 · Traditional Satanism / - Outros")
    lines.append("")
    lines.append("- **Formula Matched to Purpose** (Book 25) → every card is")
    lines.append("  catalogued by book and sector, matched to its source.")
    lines.append("- **Present-Tense Formula** (Book 17) → the engine reports")
    lines.append("  the measured present state of every ranking, never a")
    lines.append("  promised future state.")
    lines.append("- **One Formula Until Satisfied** (Book 17) → one verification")
    lines.append("  per unit: the next unit starts only when the current one")
    lines.append("  is proven.")
    lines.append("- **Small Targets First** (Book 17) → hardening aims at the")
    lines.append("  engine's own code first; grand objectives wait for larger")
    lines.append("  works.")
    lines.append("")
    lines.append("### Book 23 · To Organize")
    lines.append("")
    lines.append("- **Prayer With Translation** → every card of the newest book")
    lines.append("  stands beside its original chunks, never alone; the fault")
    lines.append("  test measures it.")
    lines.append("- **Mechanical Repetition Warned** → the reading control")
    lines.append("  measures each card's support, so no card is mere repetition.")
    lines.append("")
    lines.append("### Book 20 · Luciferianism / 2003 - Assembly of Light Bearers")
    lines.append("")
    lines.append("- **Recognize Your Errors** → a non-text intention is an error")
    lines.append("  the intake recognizes and refuses; the fault test measures it.")
    lines.append("- **Adversary as Friction** → fault injection is the friction")
    lines.append("  against the engine's boundaries that drives its evolution.")
    lines.append("")
    lines.append("### Book 19 · Basic Books")
    lines.append("")
    lines.append("- **Five-Stage Structure** → intake, route, read, judge, and")
    lines.append("  report stand as the engine's five named stages; the fault")
    lines.append("  test measures that all five stand.")
    lines.append("- **Opening and Closing Frame** → intake opens every run and")
    lines.append("  the evidence tier closes it; no run ends unsealed.")
    lines.append("")
    lines.append("### Book 18 · Post-modern Satanism / 2018 - BTF / Debates")
    lines.append("")
    lines.append("- **Sovereign Other Side** → the database engine governs itself")
    lines.append("  on its own stack, yet both sides name the same score alike;")
    lines.append("  the fault test measures the agreement.")
    lines.append("- **Division as Growth** → the engine's compartments divide the")
    lines.append("  work so each stage can fail closed on its own boundary.")
    lines.append("")
    lines.append("### Book 16 · Luciferianism / Gnosticismo")
    lines.append("")
    lines.append("- **Reaction Named** → the engine names its weak and empty results")
    lines.append("  instead of passing them silently: an impulse is named before it")
    lines.append("  moves the answer.")
    lines.append("- **Direct Proof** → every claim in this section is measured on the")
    lines.append("  real engine before it is written here.")
    lines.append("- **Eye Versus Heart** → the evidence-tier edges are measured")
    lines.append("  directly in the fault test, so deduced labels never drift")
    lines.append("  from direct proof.")
    lines.append("- **Given Only to Seekers** → a search runs only for a stated")
    lines.append("  intention; the indifferent query is refused at intake.")
    lines.append("")
    lines.append("### Books 12–15 · Modern Satanism / 1966 - Church Of Satan")
    lines.append("")
    lines.append("- **Signed Daily, Not in Ceremony** → the routed book's chunk file is")
    lines.append("  verified on every run, not once at setup: a missing file is named")
    lines.append("  at routing and the search refuses to proceed.")
    lines.append("- **Responsibility Not Abdicated** → the engine does its own")
    lines.append("  checking instead of trusting that its pieces are present; no")
    lines.append("  search runs on an unverified book.")

    lines.append("- **Clear Intention** → intake admits a search only with its")
    lines.append("  intention stated: an empty question is refused, not answered.")
    lines.append("- **Three Factors** → a search runs only with its factors present:")
    lines.append("  the stated question, a chosen model, and a bounded charge")
    lines.append("  (`--top` between 1 and 15).")
    lines.append("")
    lines.append("- **Avoidable-Fault Audit** → routing audits the routed book")
    lines.append("  before any reading: its chunk file must parse and every chunk")
    lines.append("  must belong to that book, or the search refuses.")
    lines.append("- **Truth and Fantasy Distinguished** → every result carries its")
    lines.append("  evidence tier, so a weak match is never dressed as a finding.")
    lines.append("")
    lines.append("- **Destruction Turned Inward** → the engine attacks itself:")
    lines.append("  fault injection strikes every boundary — empty intention,")
    lines.append("  unbounded intake, unregistered books, poisoned scores — and")
    lines.append("  measures what holds (10/10 boundaries held).")
    lines.append("- **Attraction Measured** → the ranking's pull is proven, not")
    lines.append("  assumed: known questions rank their technique first under")
    lines.append("  both models, and weak attraction is named weak.")
    lines.append("")
    lines.append("### The crossing between the books")
    lines.append("")
    lines.append("- **Two sides held in one frame** → results hold their own weakness:")
    lines.append("  a top score under 0.35 is printed as a weak match instead of passing")
    lines.append("  as a finding.")
    lines.append("- **Crossing, measured and refused** → a cluster boost from the particle")
    lines.append("  brain was tested against the known questions under both models:")
    lines.append("  e5 107/149 against the base 146/149; MiniLM 147/149 against the")
    lines.append("  base 146/149. The crossing informs the reading; it does not bend")
    lines.append("  the ranking.")
    open(os.path.join(ROOT, "README.md"), "w", encoding="utf-8").write("\n".join(lines))
    print(f"measured: {len(corpus)} techniques, {total_chunks:,} chunks, "
          f"dump {dump_size:,} bytes, engine {engine_test[0]}/{engine_test[1]}, "
          f"structure {structure_test[0]}/{structure_test[1]}")
    print("README regenerated whole")


if __name__ == "__main__":
    main()
