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

## The eleven books, measured

### Book 1 — Traditional Satanism / Demonologia / Lilith

15 techniques from 46 chunks:

- **Banishing Frame** (`bt-01`)
- **Spoken Intention** (`bt-02`)
- **Circle Formation** (`bt-03`)
- **Alternating Mantra** (`bt-04`)
- **Shared Visualization** (`bt-05`)
- **Sound as Trance Driver** (`bt-06`)
- **Incorporation Signal** (`bt-07`)
- **Cast Offering** (`bt-08`)
- **Dual-Aspect Invocation** (`bt-09`)
- **Myth Study First** (`bt-10`)
- **Sacred Language** (`bt-11`)
- **Thanksgiving and Closure** (`bt-12`)
- **Single Entry** (`bt-13`)
- **Separation Before Closure** (`bt-14`)
- **Candlelit Space** (`bt-15`)

### Book 2 — Luciferianism / 1995 - Iluminattis

12 techniques from 13,179 chunks:

- **Bloodline Mapping** (`bt-16`)
- **Front Structures and Proxies** (`bt-17`)
- **Controlled Opposition** (`bt-18`)
- **Information Control** (`bt-19`)
- **Advisor Placement** (`bt-20`)
- **Monopoly Formation** (`bt-21`)
- **Secrecy Discipline** (`bt-22`)
- **Private Intelligence Advantage** (`bt-23`)
- **Institutional Capture by Funding** (`bt-24`)
- **Crisis-to-Institution Sequence** (`bt-25`)
- **Sealing and Oath Binding** (`bt-26`)
- **Wholesome-Front Deception** (`bt-27`)

### Book 3 — Luciferianism / Maçonaria

8 techniques from 312 chunks:

- **Federation by Assembly** (`bt-28`)
- **Archival Codification** (`bt-29`)
- **Regularity as Exported Standard** (`bt-30`)
- **Temple Symbolism as Moral Template** (`bt-31`)
- **Lodge as Workshop** (`bt-32`)
- **Admission Testing by Greeting** (`bt-33`)
- **Degree Ladder** (`bt-34`)
- **Founding-Date Challenge by Minutes** (`bt-35`)

### Book 4 — Traditional Satanism / Maçonaria

10 techniques from 746 chunks:

- **Source-Trail Argument** (`bt-36`)
- **Original-versus-Interpolation Reading** (`bt-37`)
- **Initiatory Equivalence Mapping** (`bt-38`)
- **Sacrificed-God Genealogy** (`bt-39`)
- **Symbol Decoding** (`bt-40`)
- **Egregore Formation** (`bt-41`)
- **Absorption and Demonization** (`bt-42`)
- **Creed as Political Code** (`bt-43`)
- **Catechism Conditioning Audit** (`bt-44`)
- **Fruit Test** (`bt-45`)

### Book 5 — Luciferianism / Maçonaria

12 techniques from 2,481 chunks:

- **Zero as Latent Field** (`bt-46`)
- **Point in Circle Manifestation** (`bt-47`)
- **Involution and Evolution** (`bt-48`)
- **Polarity as Instruction** (`bt-49`)
- **Third-Term Triangle Formation** (`bt-50`)
- **Triangle Equality Test** (`bt-51`)
- **Grade-Staged Symbol Disclosure** (`bt-52`)
- **Four as Materialization** (`bt-53`)
- **Five as Anti-Equilibrium** (`bt-54`)
- **Septenary Correspondence** (`bt-55`)
- **Eightfold Conduct Audit** (`bt-56`)
- **Decalogue as Lodge Ethics** (`bt-57`)

### Book 6 — Luciferianism / Maçonaria

12 techniques from 4,247 chunks:

- **Evidence Taxonomy First** (`bt-58`)
- **Chronology as Falsification** (`bt-59`)
- **Plagiarism Fingerprinting** (`bt-60`)
- **Witness Credibility Audit** (`bt-61`)
- **Motive Audit** (`bt-62`)
- **Language Forensics** (`bt-63`)
- **Invented Geography Test** (`bt-64`)
- **List Falsification by Denial** (`bt-65`)
- **Place and Jurisdiction Verification** (`bt-66`)
- **Source-Subtraction Audit** (`bt-67`)
- **Authority Laundering** (`bt-68`)
- **Denial-Proof Design** (`bt-69`)

### Book 7 — Luciferianism / 1995 - Iluminattis

12 techniques from 13,222 chunks:

- **Assessment Before Structuring (Claimed)** (`bt-70`)
- **Hidden Core with Decoy Fronts (Claimed)** (`bt-71`)
- **Double-Bind Split Model (Claimed)** (`bt-72`)
- **Layered Access Codes (Claimed)** (`bt-73`)
- **Story-Script Mapping (Claimed)** (`bt-74`)
- **Esoteric Dual Language (Claimed)** (`bt-75`)
- **Gatekeeper Layering (Claimed)** (`bt-76`)
- **Internal-World Structuring (Claimed)** (`bt-77`)
- **Defense in Depth and Backups (Claimed)** (`bt-78`)
- **Milieu Control (Claimed)** (`bt-79`)
- **Media Trigger Catalog (Claimed)** (`bt-80`)
- **Disbelief Barrier (Claimed)** (`bt-81`)

### Book 8 — Luciferianism / Maçonaria

17 techniques from 5,380 chunks:

- **Cross-Cultural Genealogy of Angelology** (`bt-82`)
- **Fall as Deliberate Incarnation** (`bt-83`)
- **Planetary Correspondence Mapping** (`bt-84`)
- **Hierarchical Ascent through Spheres** (`bt-85`)
- **Threefold Spiritual Typology** (`bt-86`)
- **Sacred-Center Axis Construction** (`bt-87`)
- **Preservation through Catastrophe** (`bt-88`)
- **Liminal Crossing** (`bt-89`)
- **Twin-Pillar Polarity Framing** (`bt-90`)
- **Graded Recognition System** (`bt-91`)
- **Death-and-Raising Pattern** (`bt-92`)
- **Serpent as Teacher** (`bt-93`)
- **Inner Outer Teaching Split** (`bt-137`)
- **Lineage Preservation through Exile** (`bt-138`)
- **Durable-Media Preservation** (`bt-139`)
- **Charter-Based Transmission** (`bt-140`)
- **Archangel Correspondence Table** (`bt-141`)

### Book 9 — Luciferianism / 1995 - Iluminattis

12 techniques from 6,350 chunks:

- **Visual-Evidence Accumulation** (`bt-94`)
- **Secrecy Architecture** (`bt-95`)
- **Plain-Sight Signaling (Claimed)** (`bt-96`)
- **Handshake Recognition Test (Claimed)** (`bt-97`)
- **Penal Signs and Due Guards (Claimed)** (`bt-98`)
- **X as Transformation Marker (Claimed)** (`bt-99`)
- **Double-Headed Eagle Duality (Claimed)** (`bt-100`)
- **Great Seal Decoding (Claimed)** (`bt-101`)
- **Oath-Penalty Secrecy System (Claimed)** (`bt-102`)
- **Triangle Polarity System (Claimed)** (`bt-103`)
- **Photo-Caption Case Method** (`bt-104`)
- **Star Talisman System (Claimed)** (`bt-105`)

### Book 10 — Luciferianism / Maçonaria

31 techniques from 19,185 chunks:

- **Mystery-School Transmission** (`bt-106`)
- **Mediated Oracle Pipeline** (`bt-107`)
- **Cave-Descent Incubation** (`bt-108`)
- **Graded Initiation with Delayed Access** (`bt-109`)
- **Aphorism as Compressed Instruction** (`bt-110`)
- **Letter-Value Analysis** (`bt-111`)
- **Body-as-Map Teaching** (`bt-112`)
- **Graded Custody of Words and Signs** (`bt-113`)
- **Ratio-Based Harmony** (`bt-114`)
- **Emblem Selection by Observed Habit** (`bt-115`)
- **Tree as Systems Diagram** (`bt-116`)
- **Protective-Circle Construction** (`bt-117`)
- **Two-Layer Encoding** (`bt-118`)
- **Trial-Gated Admission** (`bt-119`)
- **Architecture as Curriculum** (`bt-120`)
- **Fragment Inventory and Reassembly** (`bt-121`)
- **Descent Stripping and Return** (`bt-122`)
- **Correspondence-Table Method** (`bt-123`)
- **Gate and Ring Ascent** (`bt-124`)
- **Encoded-Text Reading** (`bt-125`)
- **Temple-Body Internalization** (`bt-126`)
- **Hidden-Order Operating Model** (`bt-127`)
- **Alchemical Process Ladders** (`bt-128`)
- **Operator-Qualification Rule** (`bt-129`)
- **Color-Sequence Reading** (`bt-130`)
- **Seven-Stage Initiation Journey** (`bt-131`)
- **Cipher Taxonomy Before Decoding** (`bt-132`)
- **Three-Temple Mapping** (`bt-133`)
- **Sevenfold Ascent Mapping** (`bt-134`)
- **Guardian-Spirit Quest** (`bt-135`)
- **Pictographic Degree Records** (`bt-136`)

### Book 11 — Post-modern Satanism / 1832 - Skull and Bones

13 techniques from 265 chunks:

- **Fifteen-Member Intake** (`bt-142`)
- **The Tomb Hall** (`bt-143`)
- **Silence as Inability** (`bt-144`)
- **Initiation Name** (`bt-145`)
- **Vertical Chains of Influence** (`bt-146`)
- **Family Roster** (`bt-147`)
- **Trust Incorporation** (`bt-148`)
- **Controlled Conflict Dialectic** (`bt-149`)
- **Closed Press** (`bt-150`)
- **Foundation Fronts** (`bt-151`)
- **Land-Grant Capture** (`bt-152`)
- **Death-Equality Skeleton** (`bt-153`)
- **Genealogical Descent** (`bt-154`)

## The crossing — what forms between the books

The crossing holds 0 pairs across 6 bridges, measured from the corpus itself.

## Cases

- `illuminati_cases.json` — 7 cases
- `maconaria_cases.json` — 7 cases
- `skull_cases.json` — 7 cases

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
- The dump round-trips: import restores all 154 technique rows and all
  65,413 book chunks across the eleven books, with their vector pairs.

This README is written by `tools/self_update_readme.py` from live
measurement over every book in the repository.
