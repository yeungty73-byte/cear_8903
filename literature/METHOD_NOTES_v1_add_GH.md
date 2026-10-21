## METHOD_NOTES GH -- 2026-10-20 (CEAR v1.0.32, turn 11) -- autopush scope, graph v0.5.6, LF-1 implemented, pdf2txt slug rule

Autopush scope (TL's question). hh_autopush commits only the --paths it is given plus its own heartbeat (<tag>_stdout.txt.hb, <tag>_live.log);
every other stdout reaches the repo through the turn-end pushdoc. That is by design (a heartbeat every 5 minutes must stay small), and
the turn-9 and turn-10 pushdocs did carry graph_*, radius_*, pdf2txt_* and ref_verify_* -- d10c498 has them. Rule A2: any stdout that
decides a gate or a verdict is listed by name in the pushdoc of the turn that produced it; the heartbeat is not its archive.

Graph v0.5.6 (patch_graph_v056). Witness: graph_mcd86a printed "(kept: nais;status;class a;transceiver;vessel type;navigation status;
speed over ground)" and the node table held 'nais' alone. Cause: v0.5.5 fell through to the twin-merge branch after keeping the protected
list. Fix: every protected member of a clique survives as its own node. Native test on a six-phrase fixture: four protected survive,
two unprotected dropped and listed. Repo selftest to run after the patch.

LF-1 implemented (patch_ais_pm_v023). fit() stores its bootstrap draws; Model C refits Model A with log(ws) (clipped at 0.5 kn) and
rescales the wind draws to per-unit-log(ws); prints and writes median, 95 per cent interval, Pr(b < -0.5) (local-source regime) and
Pr(b > -0.2) (background regime). Native check on a synthetic local-source series (true -1.0): median -1.07, Pr_local 1.00, Pr_background
0.00. Assumption: 1/u dilution is the right physics for a near-ground source at 3-5 km (the line-source and plume-spread papers in the
repo); check: the regime probabilities themselves; action: if background regime, the daily-mean outcome is retired in favour of the
hourly local increment (GF M2-M3) before any further ship term is fitted.

pdf2txt slug rule (P3). hh_pdf2txt writes text_lit\repo\literature\<title with hyphens replaced by spaces>.txt and --only matches the
normalized title, so substrings are given with spaces; the turn-9 hyphenated substrings matched nothing and the turn-10 ones matched.
The inventory refresh after each pull records the real path (P2), which is how pushdoc resolved the files this turn.

Still open and unchanged: fig 10 (DLM route, GG Q1); SO2 and traffic space-time diagnostics; six prose columns into SIGNPOST boxes;
maneuver mode; second harmonic; 2025 column map; class-split V6 and LF-1 at STOP 2; autopush stash-before-pull.
