#!/usr/bin/env python3
"""Particle brain over the technique corpus.

Techniques are particles. Crossing pairs attract; everything else
repels lightly. After the simulation settles, clusters are read off
the particle positions and measured against the books.
"""
import json
import os
import sys

import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
from engine import MODELS, embed, embed_cached, load_session  # noqa: E402


def main():
    corpus = json.load(open(os.path.join(ROOT, "corpus.json"), encoding="utf-8"))
    crossing = json.load(open(os.path.join(ROOT, "data", "crossing.json"), encoding="utf-8"))
    ids = [c["id"] for c in corpus]
    index = {tid: i for i, tid in enumerate(ids)}
    n = len(corpus)
    session = load_session(MODELS["e5"])
    vecs = embed_cached(session, "e5", [c["text"] for c in corpus])
    vecs = vecs / np.linalg.norm(vecs, axis=1, keepdims=True)
    sim = vecs @ vecs.T
    np.fill_diagonal(sim, 0.0)
    attract = np.clip(sim - 0.75, 0, None)
    for pair in crossing.get("pairs", []):
        a, b = pair.get("a"), pair.get("b")
        if a in index and b in index:
            attract[index[a], index[b]] += 0.5
            attract[index[b], index[a]] += 0.5
    rng = np.random.default_rng(42)
    pos = rng.normal(size=(n, 2))
    for step in range(120):
        diff = pos[None, :, :] - pos[:, None, :]
        dist = np.linalg.norm(diff, axis=2) + 1e-6
        pull = (attract / dist)[:, :, None] * diff
        push = (-0.05 / dist)[:, :, None] * diff
        pos += 0.05 * (pull.sum(axis=1) + push.sum(axis=1))
        pos -= pos.mean(axis=0)
    # clusters: connected components within radius
    dist = np.linalg.norm(pos[None, :, :] - pos[:, None, :], axis=2)
    seen = set()
    clusters = []
    for i in range(n):
        if i in seen:
            continue
        stack, comp = [i], []
        while stack:
            j = stack.pop()
            if j in seen:
                continue
            seen.add(j)
            comp.append(j)
            stack.extend(k for k in range(n) if attract[j, k] > 0.15 and k not in seen)
        clusters.append(comp)
    clusters.sort(key=len, reverse=True)
    print(f"particles: {n}")
    print(f"clusters: {len(clusters)}")
    for comp in clusters[:8]:
        books = sorted({corpus[i].get("book") for i in comp})
        names = [corpus[i]["id"] for i in comp[:6]]
        print(f"cluster of {len(comp)} · books {books} · {names}")
    json.dump(
        {"positions": pos.tolist(), "clusters": [[ids[i] for i in c] for c in clusters]},
        open(os.path.join(ROOT, "data", "particle_brain.json"), "w"))
    print("written: data/particle_brain.json")


if __name__ == "__main__":
    main()
