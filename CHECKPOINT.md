# CHECKPOINT.md -- CEAR chat scaffold (write-before-wipe)
Updated 2026-10-11 03:2x CDT (04:2x ET), chat v1.0.14, v11. Read this first in a new chat; it is the state, not the history.

## State of main: eec88df
hh_preliminary_analysis.tex on main is v7.74 (284,719 bytes). TL saved the assistant's whole-file attachment over the repo copy before running
build_v774.py, so the build's first anchor (the v7.73 tab:model row) was already gone and the assertion fired; that is the expected outcome,
not a fault. build_v774.py + build_v774_edits.json remain the reproducible derivation v7.73 -> v7.74 and run cleanly against
hh_preliminary_analysis_v773_backup.tex. Still owed: two pdflatex passes on v7.74 and the log check (Overfull / Float too large / Missing /
undefined); commit the PDF. hh_grab_met_inputs.py v0.5 ran: met/ksav_1min_hourly_v1.csv now has *_ms columns and speed_unit = knots,
met/kchs_soundings_v1.csv rebuilt from both IGRA zips (1,005 soundings). hh_figures_v2.py is still not in the repo (root has hh_figures.py
only), so fig_femrecon cannot be regenerated on the aligned basis yet; its caption says so.

## v7.74 content (on the aligned join; see v10 for the numbers)
tab:model og -1.30 / -0.72 / -0.52 (none / ty / loo), wv -0.93 / -0.43 / -0.18, hh -0.95 / -0.65 / -0.40, FEM -2.37 / -1.58; wv and hh
intervals include zero under every xi. Placebo panel: fictitious 2025-11-01 gives T640 -0.69 +- 0.47, og -0.55 +- 0.32 (cover zero);
fictitious 2025-07-15 gives T640 +1.56 +- 0.54, wv +0.60 +- 0.23 (exclude zero, positive). New remark 'Two anemometers, one hour label'.
SO2 detection-limit sentence in the AQS inventory panel. All new text written as complete sentences.

## Prose rule (agreed 03:13 CDT, binding on every future edit)
Fragments are out: no noun stacks, no 'two noun, one noun' lists, no arrow-chains standing in for a sentence. Complete sentences are the
unit, and a sentence's verb, adjective or adverb may be mathematical or logical notation -- '$\delta_{og} < 0$ under every $\xi$', '$A \wedge B
\Rightarrow C$', '$\therefore$' -- so long as the sentence still has a subject and a predicate and makes one claim. Table cells and % comments
may be compressed; captions, remarks, panels and body text may not. Audit each new paragraph for: a subject that acts, one claim per
sentence, movement from premise to reading, and no filler words (carry, close, owe, witness, pillar, robust-as-ornament).
The pre-v7.74 text has the same faults in places (Section 0 purpose lines, S7.5 bridge line); a whole-document prose pass is a separate,
deliberate commit, not something folded into a numbers commit.

## On the external audit TL forwarded (Gemini, 03:01 CDT)
Valid: the fragment diagnoses in Section 0; the tcolorbox frame colour is bbcrimson on the reader guide (a palette choice shared with the
title box, TL's call). Refused: its rewrites inflate register ('ironclad', 'unassailable', 'extreme operational envelope') and one changes
meaning (S7.5 Louisville 2-9%); its 'presentation matrix' quotes numbers that exist in no table (a delta_og interval [-1.3, -0.6], 'Prob >=
0.98', 'e = 0.41 [0.34, 0.49]', a 'Fonseca-Ferreira-Migon prior'); its closing questions refer to work never built ('dline tracking prefix
fix', an MCMC pass). Nothing from that matrix enters the TeX.

## Next item (ranked 1 since v6): the two-year pre-period
purpleair_pull.py reaches back: --start 2024-06-01 --end 2025-06-01, dry run first (prints estimated points per sensor), then --go --ids
55353,176259,203179,177899 (og, wv, ty, hh; SENSORS in hh_hourly_join.py). hh_hourly_join.py v3 globs every purpleair/pa_[0-9]*.csv and
de-duplicates by (site, hour), so the new files join without a code change. Then: join -> hh_model v3 (new script: year-month gamma option,
placebo grid over every month 2024-07..2026-04, same fit_site core) -> read. The question it answers: does the port-sector x post
interaction survive when the calendar-month effects are freed from the single summer-against-summer contrast.

## After that, in order
2. 1002-wind refit once 61103/61104 cover the post window (AQS re-pull in November). 3. hh_figures_v2.py into the repo; regenerate
fig_femrecon on the aligned basis. 4. Whole-document prose pass (Section 0 and S7.5 first). 5. GPA gate counts / NPMRDS when they arrive.
6. ACS areal join once Kait's street list fixes the four perimeters.

## Rules
Nothing survives a wipe unless pushed or attached. Scripts and tables in the same commit. No TeX number without a met/ row. One basis per
contrast; name the estimand; every interaction gets a placebo date before it is read as an effect. Pull before commit. Author-facing notes are
% comments. Wind source is part of the estimand: say which anemometer labelled the hour. An unidentified estimate is reported as unidentified,
never as a null. A regulatory series that changes character across a year boundary is a data-quality question first. Before joining two
hourly sources, state each one's label convention in the script header. A placebo grid is read in both directions. New text is written in
complete sentences; notation may serve as predicate, fragments may not.
