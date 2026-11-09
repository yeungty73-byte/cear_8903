## METHOD_NOTES add EZ -- 2026-10-18 17:45 CDT (18:45 EDT) (CEAR v1.0.30, second session)  [private]
### TL run 17:25 CDT (commit 463c81b)
tab:modelchecks score 1 -> 3. Build 3 lines: microtype L206 and p. 53 box (justified, cv); tcolorbox at L1316: 'The upper box part has
become overfull on input line 1316' -- the derivation environment (a tcolorbox) holding the aggregation-admissibility panel is longer than
the page allows for a non-breakable upper part. Remedy: make derivation breakable (tcolorbox library tcbbreakable is loaded; add
`breakable` to the environment options) or split that panel's Staircase and Status into a second panel. Patch cy, after TL confirms the
environment definition line (findstr /N /C:"newtcolorbox" /C:"derivation" hh_preliminary_analysis.tex | findstr /C:"newtcolorbox").
graph_die86b_stdout.txt was not in the push (it lives in the sandbox only); pushed with this commit's notes instead.
### 'Say' in the section-8 title
TL: admissible if it rhymes with what was established. It does -- the title is the document's own declaration of the admissibility
boundary (fig:ladder, right panel). Section 8 keeps its title; hh_fig_story_audit gets the one-line exemption for \\tabback arguments
(patch_storyaudit_v012, next turn), so the title stops counting as a banned token in captions.
### Thesis foundations -- see ANALYTICS_COVERAGE_v1.md
Established and graded: redlining -> 2010 burden (five-stratum Identity K, CUA terms supported); traffic class -> receptor excess (NO2
heavy, PM2.5 light, likelihood-free); corridor not gate (TEMPO); admissibility of every series. Partial: dispersion as dilution weight
only; cool-season L1. Open: route choice (no model yet; rule to write as a Bayesian aggregate route-share model on TADA counts with
route-time costs), redlining x traffic (Das Gupta ready, waits on tract tercile), RLINE-type forward model, Kitagawa/Das Gupta citations.
Data not exhausted: TEMPO weekday-weekend by tract with block-file race shares is feasible now; other CUAs in the Lane file as
comparators; ga511 incident days as rerouting experiments; mixing height into L1.
### GPA requests (dataRequestsEML; CEAR scope)
R002587: items 3-5 have no responsive documents; items 1-2 costed at about $280 (8 h at $35); 30-day clock from the second-notification
letter. R002588: clarification asked without content. Drafts in dataRequests/GPA_R002587_reply_v1.md (narrow to monthly totals and the
existing turn-time summary, withdraw 3-5, ask for a revised estimate and whether the free quarter-hour covers one existing file) and
GPA_R002588_reply_v1.md (point at the published figures and ask for their definition page). Neither accepts a fee. TL to confirm the
date of the $280 letter so the clock can be entered in DATA_REQUESTS.md.
