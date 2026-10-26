# HM61 review of the HM60 manuscript checkpoint

## Identity and scope
Checkpoint:727f2efd0f80b85610a7918d0d0acd7c461c1a24.
Manuscript SHA256:78a2db20b5ac17aaf3e07a0162bc70ef06f5233e1763a815b91b2848aebe713d.
Reported PDF SHA256:df65efb1eb2f603ec86fa7d45cdb470e3e94d5fcb276df60716ba1041e05f776;68 pages;14627641 bytes.
Source integrity checked natively. PDF bytes not retrieved;rendered review NOT performed;Dropbox mirror NOT performed. No new model was fitted.

## Source integrity
The prior manuscript was reconstructed with the exact41-line addition from the commit diff. Its SHA256 matches the execution receipt. Removing that addition reproduces the prior source byte-for-byte under LF normalization. All prior text and bibliography remain. The lower page count is not explained by source deletion;rendered completeness remains to be checked. New labels:sec:levels,dr:levels,tab:levels60,tab:calendar60.

## Warning disposition
Retrieved warning_context.txt contains only the microtype footnote-patch warning at input line208,begin-document. Source scanning after comment removal found no footnote,footnotetext or footnotemark commands. Disposition:retain and document this unused-footnote-path warning;do not change global typography merely to suppress it. This source-based disposition does not certify rendered pages. No other warning is shown in the retrieved context file.

## Reading notes
Thompson,S.K.(2012).Sampling(3rd ed.).Wiley,printed pp.148-149,sections11.6-11.7,PDF pages159-160. Native graph:25 nodes,109 positive-PMI edges,radius3.204,three of seven paragraphs cover four seeded phrases. Read the conditional/unconditional variance distinction and the requirement that population stratum weights be known. CEAR's equal observed-month weights define a chosen sensitivity target;they are not estimated population exposure weights. The textbook's sampling-design assumptions are not asserted for these sensor observations.

## Method notes
On the displayed one-week results,all-four equal-month targets assign2/13 of their mass to single-block months;Woodville-Tybee and Ogeecheeton-Woodville pairwise targets assign2/27. A single-block month mean is invariant to its common block weight:weighted sum divided by weighted count cancels that weight. Native synthetic cancellation test passed. Narrower intervals therefore cannot be advertised as a demonstrated gain in population precision. Ogeecheeton and Hudson-Tybee pairwise one-week results report no single-block months,but this alone does not establish missingness or spatial assumptions.

Retain the HM60 intervals as conditional sensitivity outputs. Shared winter-minus-summer draws test differences across the represented seasonal records,not a year-controlled causal meteorological effect. Simulation fractions0 and1 are not exact posterior certainty. Do not compare marginal posterior medians as if they obeyed draw-level subtraction identities.

## Release gate
The compiled68-page hh_preliminary_analysis.pdf must be retrieved and rendered before the shared CS8903_CEAR/cear_8903_prelim.pdf is replaced. Older attached PDFs must not be substituted. No analytical rerun or recompilation is presently justified by the sole documented warning. The next task is rendered inspection,not another model.
