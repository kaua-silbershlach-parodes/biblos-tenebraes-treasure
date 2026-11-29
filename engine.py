#!/usr/bin/env python3
"""Semantic search over the hardening techniques in corpus.json.

The engine is Oracle's own augmented ONNX embedding models, run
unchanged: the tokenizer and the pre/post-processing are baked into
each model file by Oracle, so the input is raw text and the output is
a 384-dimension embedding. Ranking is cosine similarity between the
query embedding and each technique's embedding.

Models (in models/, Oracle's prebuilt augmented exports):
  minilm  all_MiniLM_L12_v2.onnx   - English-first, 384 dimensions
  e5      multilingual_e5_small.onnx - 100 languages, 384 dimensions

Usage:
  python engine.py "how do I refuse unknown routes by default"
  python engine.py "como limitar permissoes de um componente" --model e5 --top 3

Requires: onnxruntime, onnxruntime-extensions, numpy
(see requirements.txt). The augmented graphs use a custom tokenizer
operator from the ONNX Runtime extensions library; without it the
model files do not load.
"""

import argparse
import hashlib
import json
import os
import sys

import numpy as np
import onnxruntime as ort
from onnxruntime_extensions import get_library_path

ROOT = os.path.dirname(os.path.abspath(__file__))
MODELS = {
    "minilm": os.path.join(ROOT, "models", "all_MiniLM_L12_v2.onnx"),
    "e5": os.path.join(ROOT, "models", "multilingual_e5_small.onnx"),
}
DIMS = 384


def load_session(model_path):
    opts = ort.SessionOptions()
    opts.register_custom_ops_library(get_library_path())
    return ort.InferenceSession(
        model_path, sess_options=opts, providers=["CPUExecutionProvider"]
    )


def embed(session, texts):
    inp = session.get_inputs()[0]
    parts = []
    for start in range(0, len(texts), 16):
        batch = texts[start:start + 16]
        outs = session.run(None, {inp.name: np.array(batch, dtype=object)})
        for out in outs:
            arr = np.asarray(out, dtype=np.float64)
            if arr.ndim == 2 and arr.shape[1] == DIMS:
                parts.append(arr)
                break
        else:
            raise RuntimeError("model produced no 384-dimension embedding output")
    return np.concatenate(parts, axis=0)


def embed_cached(session, model_name, texts):
    """Embed documents once, then reuse: keyed by model + exact texts.

    Book 2's Private Intelligence Advantage applied to the engine itself:
    repeated searches must not pay the full embedding cost again.
    """
    key = hashlib.sha256(
        (model_name + "\n" + "\n".join(texts)).encode("utf-8")
    ).hexdigest()
    cache_dir = os.path.join(ROOT, "data", ".embedding-cache")
    cache_file = os.path.join(cache_dir, key + ".npy")
    if os.path.exists(cache_file):
        vecs = np.load(cache_file)
        # Book 2's Sealing and Oath Binding: the cache is used only
        # under its seal — right shape, finite values, no empty rows.
        if (
            vecs.shape == (len(texts), DIMS)
            and np.isfinite(vecs).all()
            and (np.linalg.norm(vecs, axis=1) > 0).all()
        ):
            return vecs
    vecs = embed(session, texts)
    os.makedirs(cache_dir, exist_ok=True)
    np.save(cache_file, vecs)
    return vecs


def evidence_tier(score):
    if score >= 0.80:
        return "strong"
    if score >= 0.50:
        return "moderate"
    return "weak"


# Compartments: no stage holds the whole picture. Intake admits and
# bounds; reading embeds; judging ranks scores against ids only;
# reporting prints lineage. Each boundary validates its input and
# fails closed, so a broken stage cannot leak into the next.
def intake(query, top):
    # Book 13: a search runs only with its intention stated and its
    # charge bounded — an empty question is refused, not answered.
    if not query or not query.strip():
        print("intake refused: a search needs a stated intention")
        return False
    if top < 1 or top > 15:
        print("intake is bounded: --top must be between 1 and 15")
        return False
    return True


def judge(scores, top):
    if scores is None or len(scores) == 0 or not np.isfinite(scores).all():
        print("judging refused: scores outside the seal")
        return None
    return np.argsort(-scores)[:top]


BOOK_PATHS = {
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
    12: "03-modern-satanism/1966 - Church Of Satan/book-12",
    13: "03-modern-satanism/1966 - Church Of Satan/book-13",
    14: "03-modern-satanism/1966 - Church Of Satan/book-14",
    15: "03-modern-satanism/1966 - Church Of Satan/book-15",
    16: "02-luciferianism/Gnosticismo/book-16",
    17: "01-traditional-satanism/- Outros/book-17",
    18: "04-post-modern-satanism/2018 - BTF/Debates/book-18",
    19: "05-basic-books/book-19",
    20: "02-luciferianism/2003 - Assembly of Light Bearers/book-20",
    21: "04-post-modern-satanism/1980 - O9A/book-21",
    22: "04-post-modern-satanism/1980 - O9A/book-22",
    23: "07-to-organize/book-23",
    24: "01-traditional-satanism/Demonologia/book-24",
    25: "01-traditional-satanism/- Outros/book-25",
    26: "01-traditional-satanism/Demonologia/book-26",
    27: "04-post-modern-satanism/1980 - O9A/book-27",
    28: "04-post-modern-satanism/1980 - O9A/book-28",
    29: "04-post-modern-satanism/2018 - BTF/book-29",
    30: "04-post-modern-satanism/Chaos Magick/book-30",
    31: "01-traditional-satanism/Demonologia/book-31",
    32: "01-traditional-satanism/Demonologia/Belial/book-32",
    33: "01-traditional-satanism/Demonologia/Lilith/book-33",
    34: "01-traditional-satanism/Rituais/book-34",
}


def route(book_n):
    """Routing compartment: chooses the book before any reading.

    Book 11's Family Roster: the roster is complete or the search
    does not run — a book missing from the roster is named.
    """
    roster = [n for n in range(1, 35) if n not in BOOK_PATHS]
    if roster:
        print(f"roster incomplete: book {roster[0]} has no registered path")
        return None
    if book_n not in BOOK_PATHS:
        print(f"no chunks for book {book_n}")
        return None
    chunk_file = "book_chunks.json" if book_n == 1 else f"book{book_n}_chunks.json"
    # Book 12: the pact is signed daily, not in ceremony — the routed
    # book's chunk file is verified on every run, and a missing file
    # is named and refused instead of abdicating the check.
    chunk_full = os.path.join(ROOT, "data", chunk_file)
    if not os.path.exists(chunk_full):
        print(f"book {book_n} chunk file missing: data/{chunk_file}")
        return None
    # Book 14: audit before trust — the chunk file must parse and
    # every chunk must belong to the routed book, or the search
    # refuses instead of ranking on a mislabeled source.
    try:
        with open(chunk_full, encoding="utf-8") as f:
            book_chunks = json.load(f)
    except (OSError, ValueError):
        print(f"book {book_n} chunk file unreadable: data/{chunk_file}")
        return None
    if not book_chunks or any(c.get("book") != book_n for c in book_chunks):
        print(f"book {book_n} chunk file fails its audit: data/{chunk_file}")
        return None
    return chunk_file, BOOK_PATHS[book_n]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("query", help="the question to match against the techniques")
    parser.add_argument(
        "--model",
        choices=sorted(MODELS),
        default="e5",
        help="e5 (multilingual, default) or minilm (English-first)",
    )
    parser.add_argument("--top", type=int, default=3, help="how many results to print")
    parser.add_argument(
        "--book",
        action="store_true",
        help="search the whole book chunks (data/book_chunks.json) instead of the technique cards",
    )
    parser.add_argument(
        "--book2",
        action="store_true",
        help="search the second book chunks (data/book2_chunks.json) instead of the technique cards",
    )
    parser.add_argument(
        "--bookN",
        type=int,
        default=None,
        metavar="N",
        help="search book N chunks (data/bookN_chunks.json) instead of the technique cards",
    )
    parser.add_argument(
        "--sector",
        default=None,
        help="route the search to one sector (e.g. 01-traditional-satanism)",
    )
    parser.add_argument(
        "--only-book",
        type=int,
        default=None,
        metavar="N",
        help="route the technique search to book N only, before ranking",
    )
    parser.add_argument(
        "--both",
        action="store_true",
        help="second reading: rank again with the other model and report agreement",
    )
    args = parser.parse_args()

    # Book 11's Fifteen-Member Intake, applied to the engine itself:
    # intake is bounded — at most fifteen results are admitted, and
    # asking for more fails closed instead of widening the intake.
    if not intake(args.query, args.top):
        return 1

    session = load_session(MODELS[args.model])
    query_vec = embed(session, [args.query])[0]
    query_vec = query_vec / np.linalg.norm(query_vec)

    book_n = args.bookN or (2 if args.book2 else (1 if args.book else None))
    if book_n is not None:
        routed = route(book_n)
        if routed is None:
            return 1
        chunk_file, chunk_path = routed
        chunk_full = os.path.join(ROOT, "data", chunk_file)
        if not os.path.exists(chunk_full):
            print(f"missing piece: data/{chunk_file}")
            return 1
        with open(chunk_full, encoding="utf-8") as f:
            chunks = json.load(f)
        doc_vecs = embed_cached(session, args.model, [c["text"] for c in chunks])
        doc_vecs = doc_vecs / np.linalg.norm(doc_vecs, axis=1, keepdims=True)
        scores = doc_vecs @ query_vec
        order = judge(scores, args.top)
        if order is None:
            return 1
        for rank, idx in enumerate(order, 1):
            c = chunks[idx]
            print(f"{rank}. [chunk {c['id']} · page {c['page']} · {chunk_path}] {scores[idx]:.3f}")
        print(f"Evidence: {evidence_tier(scores[order[0]])}")
        if scores[order[0]] < 0.35:
            print("Weak match: the best passage is only loosely related to the question.")
        return 0

    corpus_full = os.path.join(ROOT, "corpus.json")
    if not os.path.exists(corpus_full):
        print("missing piece: corpus.json")
        return 1
    with open(corpus_full, encoding="utf-8") as f:
        corpus = json.load(f)
    if args.sector:
        corpus = [c for c in corpus if c.get("sector") == args.sector]
        if not corpus:
            print(f"no techniques routed to sector {args.sector}")
            return 1
    if args.only_book is not None:
        corpus = [c for c in corpus if c.get("book") == args.only_book]
        if not corpus:
            print(f"no techniques routed to book {args.only_book}")
            return 1

    docs = [f"{item['title']}. {item['text']}" for item in corpus]
    doc_vecs = embed_cached(session, args.model, docs)
    doc_vecs = doc_vecs / np.linalg.norm(doc_vecs, axis=1, keepdims=True)
    scores = doc_vecs @ query_vec

    order = judge(scores, args.top)
    if order is None:
        return 1
    for rank, idx in enumerate(order, 1):
        item = corpus[idx]
        # Book 11's Genealogical Descent: every result names its lineage.
        print(f"{rank}. [{item['id']}] {item['title']} — {scores[idx]:.3f} · book {item['book']} · {item['path']}")
    print(f"Evidence: {evidence_tier(scores[order[0]])}")
    if scores[order[0]] < 0.35:
        print("Weak match: the best technique is only loosely related to the question.")
    if args.both:
        other = "minilm" if args.model == "e5" else "e5"
        other_session = load_session(MODELS[other])
        other_q = embed(other_session, [args.query])[0]
        other_q = other_q / np.linalg.norm(other_q)
        other_vecs = embed_cached(other_session, other, docs)
        other_vecs = other_vecs / np.linalg.norm(other_vecs, axis=1, keepdims=True)
        other_top = corpus[int(np.argmax(other_vecs @ other_q))]["id"]
        agrees = "agrees" if other_top == corpus[order[0]]["id"] else "disagrees"
        print(f"Second reading ({other}): top {other_top} — {agrees}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
