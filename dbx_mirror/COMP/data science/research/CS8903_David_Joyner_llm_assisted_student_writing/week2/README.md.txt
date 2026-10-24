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
