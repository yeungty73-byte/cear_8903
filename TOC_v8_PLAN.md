# TOC_v8_PLAN.md -- from 'preliminary analysis' to the analysis document (CEAR v1.0.16, 2026-10-11)

## Where the sections stand (v7.79)
0 Purpose | 1 Setup (universe, state line, invariant line) | 2 Estimand | 3 Identification | 4 Data Quality | 5 Space-Time |
6 Descriptive Results | 7 Model (7.1 step or ramp; 7.2 covariance and SE; 7.3 NO2 analogue; 7.4 checks C1-C12; 7.5 exact computations;
7.6 model checks M1-M4) | 8 Admissible Statements -- What the Evidence Lets Us Say | 9 Pending Data | References.
The 10-10 and 10-11 work (placebo grid, port trend, source split, heavy-vehicle dose, receptor health, vessel calls, openings,
missingness) sits as remarks, figures and tab:localstatus3/4 rows inside 7.5 and 9. Section 8 is one table (tab:adm), one ladder figure
and the remark under the table.

## Target: Section 8 is the analysis; 0-7 are its precursors; 9 is the ledger
8 What the Evidence Lets Us Say
  8.1 Statements and their status      tab:adm, fig:ladder, S1-S13, the remark under tab:adm (unchanged content; moves first)
  8.2 Instruments                       Receptor health (west/east; channels); Two anemometers, one hour label; FEM reconciliation and
                                        basis (rem 'Basis, and a fourth receptor', fig:femrecon); the Google field (fig:gaq_resolution)
  8.3 Events of record                  Openings of record (events/openings_v1); the lay berth; Vessel calls beside the SO2 record;
                                        the SO2 regimes (met/vessel_dose_regimes_v1)
  8.4 Doses                             Heavy-vehicle dose by month; tab:tadawin, tab:tadasample, tab:blockdesign; crossing blockage;
                                        missingness by wind sector (met/hh_missing_by_sector_v1)
  8.5 Dating the change                 Two-year design; placebo grid (fig:placebogrid); port-source trend (fig:porttrend); two sources,
                                        two dates (fig:sourcesplit); placebo opening dates (tab:placebo); the Reading paragraph
  8.6 Parties and measures              tab:measures; the carrier panel (route choice, assignment, cycle); joint-gain status
9 Pending Data                          requests and clocks only (tab:pending); the Drakewell extract tables move to 8.4

## Mechanics (each phase is one build_v78x with asserted anchors; every moved block is a whole environment)
v7.80  \subsection headers 8.1-8.6 inserted; the four 10-11 remarks (dose, receptor health, vessel calls, openings) cut from after
       tab:tadawin and inserted under 8.4 / 8.2 / 8.3 / 8.3; the 'Two anemometers' remark and the 'Basis' remark cut from 7 and inserted
       under 8.2; fig_met_equivalence file supplied (hh_fig_met_equivalence.py) so the box compiles. Numbers do not change.
v7.81  Two-year design remark, the three figure* environments, tab:placebo and the Reading paragraph move to 8.5; tab:tadawin,
       tab:tadasample, tab:blockdesign and the extract prose move to 8.4; 9 shrinks to tab:pending + the request paragraphs.
v7.82  Prose pass over the moved text and over Section 0 and 7.5, under the rule below. tab:localstatus1-4 stay in 9 as the audit trail.

## The prose rule, extended (binds v7.80 onward)
1. No fragment: every sentence has a subject and a finite verb. The words carry, close, robust, leverage, delve, navigate, landscape,
   crucial, key (as adjective), and their relatives do not appear in new text. Domain keywords stay as words (port sector, T640, Turner
   class, CR1, TV, FEM).
2. Where a sentence states a relation between defined objects, it is written as a formal line and the sentence around it names only the
   objects: quantifiers (forall, exists), implication and equivalence, the turnstile for 'rests on', set membership and measure notation,
   inside the SIGNPOST frame already in the Reader Guide (Stage = universe; Invite = predicates; Gauge = measure; Note = state line;
   Pigeonholes = partition; Oath = invariant; Staircase = monotone descent; Tab = cost). Example: 'Hudson Hill's rows carry a selection
   term' becomes 'forall w in {ctrl25, post26}: Pr(missing | Port, w, hh) > Pr(missing | not Port, w, hh) + 0.12, therefore the DiD at hh
   is not identified under A4 (ignorable missingness)'.
3. A figure title is notation; the sentence belongs in the caption; the caption ends in a judgement line.
4. Every number in the body has a met/ row; every date has an events/ row with a URL.

## Git block convention (from v1.0.16 onward)
TL compiles on Overleaf before committing, so every TeX block reads: git add hh_preliminary_analysis.tex <backup>.tex cear_8903_prelim.pdf
prelim_log.txt, and the log lines (Overfull, Missing, undefined, Float too large) are pasted back in the same message.
