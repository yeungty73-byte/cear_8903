## READING_NOTES GI -- 2026-10-20 (CEAR v1.0.32, turn 12) -- Spadon et al. (AISdb, Dalhousie, preprint 2024) and the verify run as a reading of the wish list

Spadon, Kumar, Chen, Smith, Hilliard, Vela, Gehrmann, DiBacco, Matwin & Pelot (2024). Maritime tracking data analysis and integration with
AISdb (preprint, Elsevier submission; arXiv 2407.08082). In literature/ as 2024-Maritime-Tracking-Data-Analysis-and-Integration-with-AISdb.
Q1 p.3 s.3.2.3: trajectory segmentation by thresholds on speed v and distance m between consecutive messages of one MMSI, "if v <= V and
   m <= M ... a segment is considered"; p.3 s.3.2.4: a noise score S = m / (m + t) when the thresholds hold and -1 otherwise, the trajectory
   rebuilt by concatenating the highest-scoring segments. Fig. 3 p.5 gives their defaults: split at 24 h gaps, distance threshold 200 km,
   speed threshold 50 kn, then 5-minute time interpolation. These are the three rules a per-vessel pass of our clip would need (GF R1):
   gap split, implausible-jump removal, uniform resampling -- the last is what makes vessel-hours exact rather than "one report suffices".
Q2 p.3 s.3.2.2: three table kinds on import -- static (ship characteristics), dynamic (movements), aggregated per MMSI -- the same split
   our per-(hour, MMSI, cls) reduction makes implicitly; the static table is where VesselType and TransceiverClass belong once, not per row.
Q3 p.4 s.3.2.9: "AIS data for many vessels often lacks static information"; AISdb fills it from MarineTraffic. Our 'other' class (GB W4) is
   partly this gap; Iphar's berth inference (GE Q3) is the free alternative to a commercial register.
Relevance. AISdb is open source (SQLite or PostgreSQL, Rust callbacks) and reads NM4 and CSV; the one-year 2023 frame clip we stream could
be loaded into it for the per-vessel pass instead of a second bespoke clip. Candidate for DATA_GRAB_CANDIDATES as tooling, not data.

The verify run as text (ref_verify_2026-10-20_v3_stdout.txt). 15 MATCH, 8 NOT_FOUND. Of the eight: five are books or reports (Train,
Rossi, Hensher, Banerjee, Cressie, EPA 2009, EPA 2022) for which Crossref offers chapter or review DOIs at sim 0.2-0.56 -- books are
cited without DOI and stay; one is the Iphar OE 2024 line where Crossref's top hit (sim 0.17) is unrelated and the DOI copied from the
paper's own reference list stands under W1. Two MATCHes need a hand check: Chambliss 2021 matched a ChemRxiv preprint DOI
(10.26434/chemrxiv-2021-p0mc7-v2) and Lane 2022 matched the supplementary file (10.1021/acs.estlett.1c01012.s001); the journal DOIs are
the parent records. Rule W4 for the verifier: strip a trailing .sNNN, and prefer type journal-article over posted-content when both
exceed the threshold.
