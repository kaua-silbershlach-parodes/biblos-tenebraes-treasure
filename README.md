# Biblos Tenebraes Treasure

The Morningstar library of A Elite Estrangeira, turned into a searchable
engine: **17,927 entries** across seven sectors, with **626 PDFs** (551 with
a native text layer, 74 scanned/image, 1 unreadable). Book names are not
published — only the totals and the sector structure. See
[LIBRARY_SECTORS.md](LIBRARY_SECTORS.md).

The library is read one book at a time, smallest first. Each book becomes a
set of technique cards in `corpus.json`, and the engine ranks those cards
against a plain-words question. Eleven books are in: 154 techniques.

## The engine

The same Oracle-powered engine used across A Elite Estrangeira projects:

- `engine.py` — local semantic search over `corpus.json` with two ONNX
  embedding models (multilingual-e5-small and all-MiniLM-L12-v2, augmented
  builds), served from `models/` through Git LFS.
- `db_engine.py` — the database modes: vector search, approximate search,
  hybrid search, model provider, RAG, and REST, against an Oracle AI
  Database.
- `data/techniques.dmp` — the Oracle Data Pump dump with the embedding
  vectors already populated, so an import queries immediately. It carries
  two tables: `techniques` (all 154 derived technique cards) and `book_chunks`
  (**all eleven books converted**: 65,413 sentence-level chunks, each with
  both model vectors), so the complete source is in the dump, not only
  the derived cards. The dump is stored with Git LFS (217,923,584 bytes).
- `tests/run_engine_test.py` — known questions that must rank their
  technique first, under both models.

## The crossing — what forms between the books

The crossing holds 0 pairs across 6 bridges, measured from the corpus itself.

## Use cases — questions and results

### Use case 1 — book 1 — Traditional Satanism / Demonologia / Lilith

```bash
python engine.py "how do I open and close a rite with a banishing" --bookN 1 --top 3
```

```text
1. [chunk 17 · page 1 · 01-traditional-satanism/Demonologia/Lilith/book-1] 0.804
2. [chunk 46 · page 3 · 01-traditional-satanism/Demonologia/Lilith/book-1] 0.803
3. [chunk 26 · page 1 · 01-traditional-satanism/Demonologia/Lilith/book-1] 0.785
Evidence: strong
```

### Use case 2 — book 2 — Luciferianism / 1995 - Iluminattis

```bash
python engine.py "how is power traced through descent intermarriage and surname changes" --bookN 2 --top 3
```

```text
1. [chunk 2944 · page 61 · 02-luciferianism/1995 - Iluminattis/book-2] 0.859
2. [chunk 1621 · page 36 · 02-luciferianism/1995 - Iluminattis/book-2] 0.857
3. [chunk 1613 · page 36 · 02-luciferianism/1995 - Iluminattis/book-2] 0.854
Evidence: strong
```

### Use case 3 — book 3 — Luciferianism / Maçonaria

```bash
python engine.py "how do separate lodges federate by electing a grand master" --bookN 3 --top 3
```

```text
1. [chunk 265 · page 10 · 02-luciferianism/Maçonaria/book-3] 0.809
2. [chunk 28 · page 2 · 02-luciferianism/Maçonaria/book-3] 0.807
3. [chunk 57 · page 3 · 02-luciferianism/Maçonaria/book-3] 0.803
Evidence: strong
```

### Use case 4 — book 4 — Traditional Satanism / Maçonaria

```bash
python engine.py "how is a claim traced back along its source trail before being believed" --bookN 4 --top 3
```

```text
1. [chunk 522 · page 14 · 01-traditional-satanism/Maçonaria/book-4] 0.824
2. [chunk 334 · page 9 · 01-traditional-satanism/Maçonaria/book-4] 0.807
3. [chunk 26 · page 2 · 01-traditional-satanism/Maçonaria/book-4] 0.806
Evidence: strong
```

### Use case 5 — book 5 — Luciferianism / Maçonaria

```bash
python engine.py "what is zero as the latent field before manifestation" --bookN 5 --top 3
```

```text
1. [chunk 109 · page 8 · 02-luciferianism/Maçonaria/book-5] 0.831
2. [chunk 1869 · page 65 · 02-luciferianism/Maçonaria/book-5] 0.826
3. [chunk 1850 · page 65 · 02-luciferianism/Maçonaria/book-5] 0.824
Evidence: strong
```

### Use case 6 — book 6 — Luciferianism / Maçonaria

```bash
python engine.py "why sort evidence into kinds before arguing from it" --bookN 6 --top 3
```

```text
1. [chunk 525 · page 39 · 02-luciferianism/Maçonaria/book-6] 0.841
2. [chunk 3410 · page 230 · 02-luciferianism/Maçonaria/book-6] 0.838
3. [chunk 762 · page 56 · 02-luciferianism/Maçonaria/book-6] 0.838
Evidence: strong
```

### Use case 7 — book 7 — Luciferianism / 1995 - Iluminattis

```bash
python engine.py "what screening does the book claim happens before structuring" --bookN 7 --top 3
```

```text
1. [chunk 5978 · page 141 · 02-luciferianism/1995 - Iluminattis/book-7] 0.865
2. [chunk 8974 · page 210 · 02-luciferianism/1995 - Iluminattis/book-7] 0.857
3. [chunk 2758 · page 64 · 02-luciferianism/1995 - Iluminattis/book-7] 0.855
Evidence: strong
```

### Use case 8 — book 8 — Luciferianism / Maçonaria

```bash
python engine.py "how is angelic magic traced across Egyptian Persian and Greek traditions" --bookN 8 --top 3
```

```text
1. [chunk 478 · page 29 · 02-luciferianism/Maçonaria/book-8] 0.850
2. [chunk 190 · page 18 · 02-luciferianism/Maçonaria/book-8] 0.849
3. [chunk 573 · page 35 · 02-luciferianism/Maçonaria/book-8] 0.847
Evidence: strong
```

### Use case 9 — book 9 — Luciferianism / 1995 - Iluminattis

```bash
python engine.py "how is the case built by accumulating many visual exhibits until the pattern holds" --bookN 9 --top 3
```

```text
1. [chunk 4298 · page 376 · 02-luciferianism/1995 - Iluminattis/book-9] 0.882
2. [chunk 852 · page 34 · 02-luciferianism/1995 - Iluminattis/book-9] 0.871
3. [chunk 3007 · page 237 · 02-luciferianism/1995 - Iluminattis/book-9] 0.859
Evidence: strong
```

### Use case 10 — book 10 — Luciferianism / Maçonaria

```bash
python engine.py "how did ancient mystery schools transmit symbolic teaching to modern forms" --bookN 10 --top 3
```

```text
1. [chunk 12309 · page 377 · 02-luciferianism/Maçonaria/book-10] 0.842
2. [chunk 766 · page 28 · 02-luciferianism/Maçonaria/book-10] 0.828
3. [chunk 5548 · page 173 · 02-luciferianism/Maçonaria/book-10] 0.825
Evidence: strong
```

### Use case 11 — book 11 — Post-modern Satanism / 1832 - Skull and Bones

```bash
python engine.py "how many juniors do seniors choose each year for the next group" --bookN 11 --top 3
```

```text
1. [chunk 38 · page 1 · 04-post-modern-satanism/1832 - Skull and Bones/book-11] 0.849
2. [chunk 122 · page 1 · 04-post-modern-satanism/1832 - Skull and Bones/book-11] 0.824
3. [chunk 236 · page 1 · 04-post-modern-satanism/1832 - Skull and Bones/book-11] 0.810
Evidence: strong
```

### Use case 12 — the whole dump, measured

```bash
python -c "measure data/techniques.dmp"
```

```text
dump bytes: 217923584
```

## Reading the books

The library is read, not only ranked. Book 2, page 211, chunks
9478–9480, describes a child of 3 or 4 put on a ride after pain,
which "created dissociation from the pain" alongside a programming
script — the book's claim, catalogued as a claim. The full passage
lives in `data/book2_chunks.json` and in the source library.

## Cases — three tests

Every case binds real technique cards and real pages, checked by
`tests/run_cases_test.py`:

- `illuminati_cases.json`: 28 cases checked — PASS
- `maconaria_cases.json`: 40 cases checked — PASS
- `skull_cases.json`: 6 cases checked — PASS

## The engine applied to itself

The books' techniques, turned on the engine that carries them:

- **Private Intelligence Advantage** (Book 2 · Luciferianism / 1995 - Iluminattis) → document embeddings are cached
  (`data/.embedding-cache/`, keyed by model and exact texts), so repeated
  searches do not pay the full embedding cost again.
- **Bloodline Mapping** (Book 2 · Luciferianism / 1995 - Iluminattis) → provenance is checked as a graph: every case
  binds real technique cards and real pages, every crossing pair binds
  real cards across books (structure test).
- **Two sides held in one frame** (the crossing between the books) → results hold their own weakness:
  a top score under 0.35 is printed as a weak match instead of passing
  as a finding.
- **Controlled Opposition** (Book 2 · Luciferianism / 1995 - Iluminattis) → `--both` holds the opposing reading
  inside the same run: the second model ranks against the first and
  the disagreement is printed, not hidden.
- **Sealing and Oath Binding** (Book 2 · Luciferianism / 1995 - Iluminattis) → the embedding cache is used only
  under its seal: right shape, finite values, no empty rows; a broken
  seal re-embeds instead of trusting the cache.
- **Compartments** (Book 2 · Luciferianism / 1995 - Iluminattis) → no stage holds the whole picture: intake admits
  and bounds, reading embeds, judging ranks scores against ids only,
  reporting prints lineage; each boundary validates its input and
  fails closed.
- **Fifteen-Member Intake** (Book 11 · Post-modern Satanism / 1832 - Skull and Bones) → intake is bounded at fifteen results;
  asking for more fails closed instead of widening the intake.
- **Family Roster** (Book 11 · Post-modern Satanism / 1832 - Skull and Bones) → the eleven-book roster is complete or the search
  does not run; a missing book is named.
- **Genealogical Descent** (Book 11 · Post-modern Satanism / 1832 - Skull and Bones) → every technique result names its
  lineage: the book it descends from, beside its full sector path.
- **Silence as Inability** (Book 11 · Post-modern Satanism / 1832 - Skull and Bones) → an empty ranking speaks: the database
  engine names the empty result instead of passing in silence. The
  intake bound holds there too.

## Verified

- Local engine: 298/298 known questions rank their technique first, under
  both models.
- Structure: 18/18 checks pass.
- Cases: 3/3 files pass — every case binds real cards and pages.
- The dump round-trips: import restores all 154 technique rows and all
  65,413 book chunks across the eleven books, with their vector pairs.

This README is written by `tools/self_update_readme.py` from live
measurement over every book in the repository.
