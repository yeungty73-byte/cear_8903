# CS 8903 — Stylometric Drift in Student Writing (Timothy Leung)

Read-only, stdlib-fast analysis layered on the Week-1 ingestion and Week-2
metric scripts. Statistician-first: no presumed break, permutation inference,
cohort-level unit of analysis.

## Pipeline order

```bash
python script.py <sem_start> <sem_end>   # Week 1 — ingest + PII-redact -> parsed_essays.jsonl
python metrics.py                        # Week 2 — per-essay stylometrics -> metrics.jsonl
python drift_analysis.py                 # Week 3-4 — drift + change-point -> 3 output files
```

All outputs are written incrementally and checkpointed, so a run terminated
at the 30-minute ceiling still leaves complete files on disk.

## Weekly Report

### Mon 7/27/2026: Week 5 — PII redaction, crash-sensitive error codes, verified citations. Please check.

#### Instructions to run
```bash
python script.py SU21 SP23
python metrics.py
python drift_analysis.py
```

#### What I accomplished this week
- **PII detection + salted-hash redaction** (`pii_redaction.py`, integrated
  into `script.py`). Student names are harvested from the student folder
  names themselves and redacted GLOBALLY across every essay text — the same
  wording always maps to the same token, e.g. `[NAME:3f9a1c2b4d5e]` — so a
  student's name is caught even inside a classmate's essay. Emails, NANP
  phone numbers, and 9-digit GT IDs are pattern-redacted. Records now carry
  `person_hash` (HMAC-SHA256 of the normalised full name, salted) instead of
  `student_id`/`student_name`; `source_path` and every log line are
  PII-safe. This directly resolves the manual-redaction burden on
  `manifest.csv`/`run.log` from the last test run. The salt lives in
  `pii_salt.txt` (auto-generated, gitignored, never submitted); without it
  the hashes are irreversible and unlinkable.
- **Fail-closed guarantee**: if redaction raises on a record, that record is
  withheld from ALL outputs (E110) rather than written raw.
- **Crash-sensitive error codes**: every distinct fail point across all four
  modules now prints a unique bracketed code (E101–E408) with a documented
  behaviour and, for fatals, a unique process exit code. See
  `ERROR_CODES.md`. A failure on the test machine is now localisable from
  one log line, with no FERPA content in the message.
- **PII leak audit in the smoke test** (`make_test_data.py`, dev-only):
  synthetic essays are salted with names, cross-student mentions,
  `Last, First` forms, emails, phones, and GTIDs; after the full three-script
  chain runs, every analytic output file is scanned for the planted PII and
  the test fails on any hit. Current status: audit clean across all 11
  analytic outputs. `structure.txt` is exempt by design — it records raw
  folder names verbatim per the PM's check-off requirement and stays inside
  the FERPA enclave.
- **Verified citations only**: all nine methodological references were
  verified against Crossref/arXiv (2026-07-27), and all nine now have
  legitimate full-text PDFs held in the local research enclave — each
  validated on title, authors, venue, and embedded DOI against its Crossref
  record. See `CITATIONS.md` for the audit protocol and per-paper status.
- Stylometric integrity: redaction tokens are stripped in `metrics.py`
  before tokenisation so hash strings never contaminate lexical statistics;
  name parts that collide with common English words (a student named
  “Will”) match Titlecase-only so running prose is not mangled.

#### Outputs (new/changed)
- `output/parsed_essays.jsonl` — now PII-redacted, keyed by `person_hash`
- `output/manifest.csv` — `person_hash` replaces `student_id`/`student_name`
- `output/pii_audit.csv` — per-record redaction counts (no raw PII)
- `ERROR_CODES.md` — unique fail-point registry
- `CITATIONS.md` — verified literature base

### Wed 7/15/2026: Week 3-4 — unsupervised drift analysis. Please check.

#### Instructions to run
```bash
python drift_analysis.py
```

#### What I accomplished this week
- Built `drift_analysis.py`, a read-only consumer of `output/metrics.jsonl`.
- Implemented the two-axis variance decomposition across the ordered semester
  series: WITHIN-group dispersion (homogenisation) and BETWEEN-group centroid
  distance (drift), computed on the corpus-standardised multivariate metric
  vector as the PRIMARY signal, with per-metric univariate versions as the
  diagnostic layer.
- Implemented an UNSUPERVISED single-break change-point scan (penalised SSE
  binary segmentation). No 2022 cutoff is assumed; the break location is
  discovered. A real-world LLM milestone overlay (ChatGPT FA22, GPT-4 SP23)
  is reported only post-hoc as a coincidence check, never as a prior.
- Inference is PERMUTATION-based (2000 resamples, +1 smoothing) because the
  series is short (~10-22 semesters); every record carries an explicit
  small-n caveat flag. Effect size (cost reduction) reported alongside p.
- Validated on synthetic data with a planted FA22 shift: the primary
  multivariate signal recovered the break at FA22 (perm p = 0.001) and the
  per-metric layer correctly isolated the driving metrics. Runtime ~6 s on
  648 essays, well under the 30-minute limit.
- Per-student longitudinal tracking scoped OUT this term per advisor decision
  (2026-07-15); recorded as a future-study recommendation.

#### Outputs
- `output/within_group.csv` — within-group dispersion per (semester[, assignment])
- `output/between_group.csv` — adjacent-semester centroid distances (+ LLM overlay)
- `output/changepoints.jsonl` — break index, semester, cost reduction, perm p-value
- `output/drift_analysis.log` — mirrors stdout


---

# 8903JoynerSummer2026tleung37
**CS 8903 Special Problems — Summer 2026**
PI: Dr. David A. Joyner | PM: Dante Ciolfi | Student: Timothy (Tin Yun) Leung

> Week-1 deliverable: file-management, folder-architecture traversal, and PDF-ingestion layer.
> Metric computation (MATTR, hedge words, discourse markers, etc.) comes in later weeks.
> `output/parsed_essays.jsonl` is the handoff artifact for downstream metric scripts.

---

## Weekly Report


### Mon 6/15/2026: Week-2 metric computation

#### Instructions to run

```bash
# Step 1 — ingestion (already done Week 1):
python script.py <sem_start> <sem_end>

# Step 2 — compute metrics:
python metrics.py
```

#### What I accomplished this week
- Implemented `metrics.py`: reads `output/parsed_essays.jsonl` and computes
  ten stylometric features per essay — MATTR (window=50), global TTR, hapax
  legomena rate, average word length, function-word ratio, sentence count,
  mean sentence length, and sentence-length variance (burstiness proxy) —
  then aggregates per `(semester, assignment_name)` cohort group.
- Outputs `output/metrics.jsonl` (per-submission records) and
  `output/cohort_metrics.csv` (mean + population std per cohort cell, the
  rows the Bai-Perron structural-break tests will consume).
- Added `output/metrics.log` mirroring stdout, consistent with `run.log`
  convention from Week 1.

### Fri 6/5/2026: Flexible traversal update

#### Instructions to run script

```bash
pip install -r requirements.txt
python script.py <sem_start> <sem_end>
```

Examples:

```bash
python script.py SU21 SP23
python script.py 'SU21' 'SP23'
```

The script walks `data/` automatically and writes outputs to `output/`:
- `structure.txt` — full `[DIR]` / `[FILE]` dump of the raw `data/` folder/file architecture
- `parsed_essays.jsonl` — one JSON record per student essay, including `text`
- `manifest.csv` — same fields as JSONL except `text`, for quick auditing
- `run.log` — stdout-style run log with summary counts

The terminal should end with:

```text
Done! Check structure.txt
```

#### What I accomplished this week
- Implemented `script.py`: full `os.walk()` architecture dump, flexible semester-folder parsing, range filtering, one-PDF-per-student handling, pdfplumber extraction with lazy PyMuPDF fallback, JSONL/CSV outputs, tqdm progress bar, and dual stdout/file logging.
- Relaxed folder parsing so the code no longer assumes one exact historical naming convention. It supports older 2019 folders without `(SSYY)`, folders with `CS6460__Educational_Technology`, and variable-length trailing numeric IDs.
- Preserved assignment and student folder-name remainders verbatim, including underscores and double underscores.
- Authored `requirements.txt` with pinned versions: pdfplumber 0.11.4, pymupdf 1.24.9, tqdm 4.66.4.
- Locally smoke-tested on synthetic data covering normal parse, no-PDF skip, and multi-PDF warning paths.

---

## Repository layout

```text
8903JoynerSummer2026tleung37/
├── data/                          # FERPA-protected; not committed to repo
│   └── <semester-folder>/
│       ├── .course_done           # possible metadata file; ignored for PDF parsing
│       └── submissions/
│           └── <assignment-folder>/
│               └── <student-folder>/
│                   ├── .copy_done # possible metadata file; ignored for PDF parsing
│                   └── <essay>.pdf
├── output/                        # generated; gitignored except .gitkeep
│   ├── structure.txt
│   ├── parsed_essays.jsonl
│   ├── manifest.csv
│   └── run.log
├── scripts/                       # future metric scripts (MATTR, etc.)
├── docs/
│   └── prereg/                    # pre-registration documents
├── references.bib
├── script.py
├── requirements.txt
└── README.md
```

## Supported folder variants

The script intentionally captures raw folder/file string values and avoids assuming one exact semester naming convention. Supported semester examples include:

```text
201902-CS6460__Educational_Technology-31125
202002-CS6460__Educational_Technology_(SP20)-11111
202005-CS6460__Educational_Technology_(SU20)-111111
```

When `(SSYY)` is absent, the script infers semester from the leading `YYYYMM` token: `02 -> SP`, `05 -> SU`, `08 -> FA`.

## FERPA / data-custody reminder

- No raw text leaves the FERPA-protected enclave.
- `parsed_essays.jsonl` stays inside the enclave; only de-identified metric vectors and section/term aggregates are exported per Joyner's data-use agreement.
- `manifest.csv` excludes essay text and is intended for auditing inside the enclave.

## Dependencies

| Package | Version | Purpose |
|---------|---------|---------|
| pdfplumber | 0.11.4 | Primary PDF text extractor |
| pymupdf | 1.24.9 | Fallback extractor, imported lazily only when needed |
| tqdm | 4.66.4 | Progress bar |

Python 3.10+ recommended.

## Upcoming weeks

| Weeks | Focus | Deliverable |
|-------|-------|-------------|
| 2–3 | Targeted lit review (EDM / L@S / SIGCSE + admissions homogeneity) | 6–8 pp annotated bibliography |
| 3–4 | Lock metric panel; pre-register break-point and RDD analyses | Pre-registration document |
| 5–7 | Compute metric panel across full term range; produce stability map | Stability-map figure + data dictionary |
| 7–9 | Run break-point, RDD, DiD; execute explanation rank-ordering | Results memo |
| 9–10 | Subgroup stratification; robustness checks | Robustness appendix |
| 11–12 | Write short paper draft (L@S 2027 WiP or EDM 2027 short paper) | 6 pp draft + figures |
