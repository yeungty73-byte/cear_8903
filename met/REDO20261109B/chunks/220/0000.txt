## AY. The counter-proposal accepted: the Readings are judged one by one, from a dump, not from metrics (CEAR v1.0.23, 2026-10-14, Fable; main 61c0832, v7.100ac)
TL: parse every Reading, judge each, write the patch from the judgement; and on each LLM-speak word ask whether it serves a specific
contextual purpose or is filler a synonym or restructuring would replace. Accepted. The metric tool is the index, not the judge.

### AY.1 hh_reading_dialectic.py v0.2
v0.1 (not mine) failed its own selftest and found five Readings because it keyed on \lead{Reading.} alone. v0.2: raw docstring; detection
widened to \lead{Reading...}, \paragraph{Reading...}, \textbf{Reading...}, bare "Reading." paragraphs and dl/dlw lines carrying
\textsc{Reading.}; "so"/"and so" counted as connectives; flat = a third of sentences bare declaratives with connectives under one per
three sentences; "overlong" above 60 words per sentence (L893 at 81 and L1570 at 64 are periods run together, not one period); an
LLM-speak lexicon (TL's ban list -- register, close, ledger, carry, say, matter, name -- plus shape, a priori, importantly, crucially,
notably, robust, nuanced, landscape, delve, underscore, highlight, leverage, holistic, testament, navigate, tapestry, pivotal, seamless,
comprehensive, multifaceted, at its core, it is worth noting, serves as, speaks to) printed hit by hit with its sentence; and
met/tex_readings_dump_v1.md, every Reading in full with its line number. Selftest: the flat six-sentence Reading is flagged flat and
pointer-tail with two lexicon hits ("Importantly", "carries"); the periodic rewrite passes clean.

### AY.2 The judgement pass, how it runs
TL attaches met/tex_readings_dump_v1.md. For each Reading: (i) kernel named in one line; (ii) limbs listed, each with the paragraph that
spends it; (iii) every lexicon hit ruled on -- kept with the reason it is the exact word (e.g. "register" as the AQS register of
monitors), or replaced (synonym) or dissolved (restructuring); (iv) the rebuilt period(s); (v) the patch line anchored on the Reading's
opening. The rulings are recorded in READING_NOTES so the same word is not re-litigated in the next chat. Readings under 60 words per
sentence with a kernel and a payoff and no hits are left alone and said so.

### AY.3 Already judged this chat (for the record)
L282 Carrier gain: "has a shape before it has a number" dissolved (AW.1). L1541 Autumn 2025: a panel line, not a Reading; relations (AU).
