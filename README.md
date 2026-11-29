# Biblos Tenebraes Treasure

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
- **Family Roster** (Book 11 · Post-modern Satanism / 1832 - Skull and Bones) → the twelve-book roster is complete or the search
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
