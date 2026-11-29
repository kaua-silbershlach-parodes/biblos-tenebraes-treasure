# Biblos Tenebraes Treasure

The Morningstar library of A Elite Estrangeira, turned into a searchable
engine: **17,927 entries** across seven sectors, with **626 PDFs** (620 with
extracted text, 6 image-only). The rest of the library:
3,844 images, 12,857 website-mirror files, and 600 other
files (documents, data, audio, archives, shortcuts). Book
names are not published — only the totals and the sector
structure. See [LIBRARY_SECTORS.md](LIBRARY_SECTORS.md).

## File types

Every entry in the library, by type. The PDFs are the books and
feed the engine; the images are identified, not opened; the
`.z` and `.html` files are a mirrored website archive; the
remaining files are loose documents, catalog data, audio,
archives and shortcuts, measured and left as they are.

| Type | Files | Size |
| --- | ---: | ---: |
| `.z` (mirror data) | 6,454 | 80.8 MB |
| `.html` (mirror pages) | 6,403 | 146.9 MB |
| `.jpg` | 2,152 | 28.7 MB |
| `.png` | 1,215 | 202.6 MB |
| `.pdf` | 626 | 2,843.9 MB |
| `.gif` | 471 | 7.5 MB |
| `.json` | 270 | 3.1 MB |
| `.txt` | 57 | 19.4 MB |
| `.jfif` | 40 | 6.8 MB |
| `.js` | 20 | 0.5 MB |
| `.url` | 18 | 0.0 MB |
| `.rtf` | 18 | 2.2 MB |
| All other types (101 extensions) | 183 | 376.8 MB |
| **Total** | **17,927** | **3,719.2 MB** |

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

The crossing holds 10,594 pairs across 6 bridges, measured from the corpus itself.

## Use cases — questions and results

### Use case 1 — find the exact passage in one book

```bash
python engine.py "how does the skeleton teach that rich and poor are equal in death" --bookN 11 --top 3
```

```text
1. [chunk 177 · page 1 · 04-post-modern-satanism/1832 - Skull and Bones/book-11] 0.843
2. [chunk 51 · page 1 · 04-post-modern-satanism/1832 - Skull and Bones/book-11] 0.815
3. [chunk 66 · page 1 · 04-post-modern-satanism/1832 - Skull and Bones/book-11] 0.813
Evidence: strong
```

## The particle brain

The techniques are particles: crossing pairs attract, the rest
repels lightly, and clusters emerge from the settled positions
(`tools/particle_brain.py`). Measured:

- 154 particles, 139 clusters

![Particle brain](data/particle_brain.gif)
- the largest cluster holds 9 techniques: bt-70, bt-81, bt-78, bt-77, bt-79, bt-75
- investigating the dissociation claims of Book 2 (page 211):
  Internal-World Structuring and Milieu Control sit inside that
  largest cluster, while Double-Bind Split Model and Story-Script
  Mapping stand isolated — the brain groups the compartment
  techniques together and leaves the split techniques alone.
  Applied to itself, the engine keeps the compartment half:
  sealed stages, no split. The trauma half stays a catalogued
  claim, never a method.
- checkpoints at steps 30/60/90/120: 139 clusters and a largest
  cluster of 9 at every checkpoint; the mean radius settles at
  0.069 — the brain holds its shape through every compartment.
- trained book by book, starting from Book 11: 13 particles and
  13 clusters after Book 11; 94 particles and 82 clusters after
  Book 7, where the largest cluster first reaches 8; 154
  particles and 139 clusters after Book 10, largest 9.

## The full library in Oracle

The whole source library was read into the database, page by
page: 626 PDFs, 65,387 pages, 119,914,698 characters, held as
99,257 chunks with book and page provenance. Six PDFs are
image-only and stay identified for a later OCR choice; 3,844
library images are identified, not opened. The full text and
its dump stay local; only the measurements are published here.

Real-time search runs inside the database: the query is
embedded in-database and ranked over the chunk vectors.
Measured on the first 24,800 embedded chunks (E5): top scores
0.849 to 0.867, warm queries at 114 to 181 ms.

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
- **Crossing, measured and refused** (the crossing between the books) → a cluster
  boost from the particle brain was tested against the known
  questions under both models: e5 107/149 against the base
  146/149; MiniLM 147/149 against the base 146/149. The crossing
  informs the reading; it does not bend the ranking.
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
