#!/usr/bin/env python3
"""Build the Obsidian reading layer over the corpus.

One note per technique, one index per book, backlinks from the
crossing pairs and the cases. The engine stays the search; the
vault is the human reading over it.
"""
import json
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
VAULT = os.path.join(ROOT, "obsidian")

SECTORS = {
    1: "01-traditional-satanism/Demonologia/Lilith/book-1",
    2: "02-luciferianism/1995 - Iluminattis/book-2",
    3: "02-luciferianism/Maçonaria/book-3",
    4: "01-traditional-satanism/Maçonaria/book-4",
    5: "02-luciferianism/Maçonaria/book-5",
    6: "02-luciferianism/Maçonaria/book-6",
    7: "02-luciferianism/1995 - Iluminattis/book-7",
    8: "02-luciferianism/Maçonaria/book-8",
    9: "02-luciferianism/1995 - Iluminattis/book-9",
    10: "02-luciferianism/Maçonaria/book-10",
    11: "04-post-modern-satanism/1832 - Skull and Bones/book-11",
}


def slug(text):
    return re.sub(r"[^A-Za-z0-9]+", "-", text).strip("-")


def main():
    corpus = json.load(open(os.path.join(ROOT, "corpus.json"), encoding="utf-8"))
    crossing = json.load(open(os.path.join(ROOT, "data", "crossing.json"), encoding="utf-8"))
    brain = json.load(open(os.path.join(ROOT, "data", "particle_brain.json"), encoding="utf-8"))
    cluster_of = {}
    for i, comp in enumerate(brain["clusters"], 1):
        for tid in comp:
            cluster_of[tid] = i
    cases_of = {}
    for name in ("illuminati_cases.json", "maconaria_cases.json", "skull_cases.json"):
        data = json.load(open(os.path.join(ROOT, "data", name), encoding="utf-8"))
        for case in data["cases"]:
            for tid in case.get("techniques", []):
                cases_of.setdefault(tid, []).append(case["name"])
    partners = {}
    for pair in crossing.get("strongest_pairs", []):
        a, b = pair.get("a"), pair.get("b")
        if a and b:
            partners.setdefault(a, []).append(b)
            partners.setdefault(b, []).append(a)
    os.makedirs(VAULT, exist_ok=True)
    by_book = {}
    for card in corpus:
        by_book.setdefault(card.get("book"), []).append(card)
        if card.get("book") not in SECTORS:
            sub = card.get("subfolder", "")
            SECTORS[card.get("book")] = f"sectors/{card.get('sector', '')}/{sub}".rstrip("/")
        note = os.path.join(VAULT, f"{card['id']} {slug(card['title'])}.md")
        lines = ["---", f"id: {card['id']}", f"book: {card.get('book')}",
                 f"sector: {SECTORS.get(card.get('book'), '')}",
                 f"cluster: {cluster_of.get(card['id'], '')}", "---", "",
                 f"# {card['title']}", "",
                 f"[[Book {card.get('book')}]] · {SECTORS.get(card.get('book'), '')}", "",
                 card.get("text", ""), ""]
        if partners.get(card["id"]):
            lines.append("## Crossing")
            titles = {c["id"]: c["title"] for c in corpus}
            for other in partners[card["id"]]:
                lines.append(f"- [[{other} {slug(titles.get(other, ''))}]]")
            lines.append("")
        if cases_of.get(card["id"]):
            lines.append("## Cases")
            for name in cases_of[card["id"]]:
                lines.append(f"- {name}")
            lines.append("")
        open(note, "w", encoding="utf-8").write("\n".join(lines))
    for n, cards in sorted(by_book.items()):
        if n is None:
            continue
        lines = [f"# Book {n}", "", f"{SECTORS.get(n, '')}", "",
                 f"{len(cards)} techniques:", ""]
        for card in cards:
            lines.append(f"- [[{card['id']} {slug(card['title'])}]]")
        open(os.path.join(VAULT, f"Book {n}.md"), "w", encoding="utf-8").write("\n".join(lines))
    print(f"vault: {len(corpus)} technique notes, {len(by_book)} book indexes")


if __name__ == "__main__":
    main()
