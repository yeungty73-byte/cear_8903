
## METHOD_NOTES add DR (2026-10-16, CEAR v1.0.27) — the 27 errors; D-axiom macros in the house shape; weight v0.2.1 takes the real KSAV σ_θ

### 1. The 27 errors (v7.100by), root cause and fix
Root cause: I named the D colour `dline`, which is the name of the counter the \dl macro steps (`\refstepcounter{dline}`). patch_v7100bx checked `"dline" in T` and so never declared the colour; patch_v7100by then found no colour anchor, skipped the \Dax/\Dref declarations, and wrote 4 \Dax + 23 \Dref into the body — 27 undefined control sequences. Fix (patch_v7100bz): colour `daxiom` 7A5A8C, declared beside `bbmodel`; `\Dax{n}` = `\hypertarget{ax:Dn}{\textcolor{daxiom}{\sffamily\bfseries Dn}}`, `\Dref{n}` = `\hyperlink{ax:Dn}{\textcolor{daxiom}{\sffamily Dn}}`. House shape confirmed from the MACRO lines: references are `\hyperref`/`\href` + `\textcolor{bb*}`; `\titlemeta` uses `\sffamily\bfseries`; the \dl line numbers are `bbnavy \scriptsize\bfseries`. Lesson for the register: a new identifier is checked against counters and macro names, not only against colour names.

### 2. Macro landscape found (for the next wiring jobs)
`\dl`, `\dlw` (numbered derivation lines, counter dline), `\dgoal` (bbcrimson Goal.), `\dqed`, `\eqnref` (bbteal, hyperref), `\reporoot`/`\gitcommit` (bbcrimson, href), `\titlemeta` (bbgolddark sans bold), `\chkline` (bbnavy). No `\Aref`/`\Cref`-style macro exists: A, C, R, M are typeset by other means (likely the `assump` theorem environment plus manual `\hyperref`). Next wiring job: find how C5 / A2 / R1 / M1 are referenced (`findstr /n /C:"C5" ...`) and give them the same `\Xax`/`\Xref` pair so all five families share one mechanism.

### 3. hh_linesource_weight.py v0.2.1 (patch_weight_v021.py)
`--sigthfile met/ksav_1min_hourly_v1.csv` (default) joins hourly σ_θ (columns hour, n_valid, ws_scalar, ws_vector, sigma_theta; n_valid ≥ 30) when the hourly table lacks a σ_θ column; σ_v = U·σ_θ then replaces the 0.5 m s⁻¹ floor hour by hour; the stdout line reports how many hours were covered. The floor stays for uncovered hours and is counted. Assumption register: "σ_v floor" → "σ_v from KSAV one-minute σ_θ where n_valid ≥ 30; floor elsewhere (count reported)".

### 4. Pre-registered reading of the v0.2.1 weight run
Meander share rises in light-wind hours (σ_θ large at low U, fig_sigma_theta). If the pair means change by < 10 % the v0.2 conclusions stand; if wv–I-516's weight changes by more, the adjusted dose test is rerun on the new weights and read under DO §4 unchanged.

### 5. Directive audit for this turn
1 reading: DI from the terms table (text owed in ASCII); reading graph queued on Pulugurtha 2008 (planning/EJ side of the alliance thesis). 2 method: v0.2.1. 3 assumptions: §3. 5/7: no new prose; the 27 errors were a declaration fault, not a prose fault. 8: D's now carry colour, font and link. 9: v0.2 vs v0.2.1 weights compared in the summary. 10: §4. 11: five items this turn, pushed natively.
