## METHOD_NOTES add EX -- 2026-10-18 17:10 CDT (18:10 EDT) (CEAR v1.0.30, second session)  [private]
### TL run 16:56 CDT (commit 521be33)
Dropbox copy confirmed: three files in CS8903_CEAR (PDF 14,605,018 bytes, TeX, prelim_log) plus hh_pushdoc's repo_mirror of six. Both
copies now run on every knit.
### Caption pass 1 (patch_v7100cw): fig:ladder (score -2) and tab:model (-1)
Method of the rewrite, per directive 6: each old caption was split into its primary purpose (what the float shows and what it decides),
its auxiliary exposition (alignment of the wind hour; the thirteen-month comparison; the missingness selection), and its sentimental
modifiers ('supported now', 'the advocacy boundary drawn explicitly', 'is now fitted', 'exactly'), which were dropped; the remainder was
rebuilt as Object -> Premise or Comparison -> Rule -> Judgement -> Status -> back-link, with the rule of each float stated in its own
terms (two error models for fig:ladder; equal missing-hour shares across sectors for tab:model) and the judgement as posterior =>
verdict => the link it feeds. The \\takeaway and \\judgement wrappers are retired for these two floats; hh_fig_story_audit should now score
both 0 or better. Unknown and left unasserted: which \\stmtref labels og's supported statements carry; the caption points at 'the og
statements of the right panel' rather than invent labels. Queue after this pass: fig:map, fig:field, fig:dlm, tab:hac, tab:speedhet,
tab:placebo, tab:logfit, tab:so2place (the dump), then the 79 floats with score 0.
### Radial expansion as standing practice (TL 16:56)
When the seeded PageRank returns hubs or boilerplate instead of reasoning, the procedure is: take the seed's pages, widen to +-1 page,
pull sentence windows around each seed, and iterate on the new phrases those windows surface until the formulation is complete; record
the quotations with folios and the rule they fix. Applied this turn to Kitagawa's per-cent-component conditions (EJ); applied two turns
ago to Das Gupta's cell floor and rate-effect caution (EI).
### Open from this turn
The boilerplate-page strip rule (EJ) is a patch to hh_pdf2txt.py's strip list, to write once the file's strip-list form is checked.
