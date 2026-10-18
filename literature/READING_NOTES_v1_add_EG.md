## READING_NOTES add EG -- 2026-10-18 15:05 CDT (16:05 EDT) (CEAR v1.0.30, second session)  [private]
### Das Gupta (1978) -- graph dec86a, run natively on the full PDF text (14 pages, 88 candidates -> 64 nodes, 470 PMI edges)
Seeds 'interaction term; rate effect; standardized rates; order'. Lift: standardized rates 28.2 (p. 99 only), order 11.8 (pp. 101-105),
rate effect 4.13 (18 sentences, pp. 99-104). Top edges: first term--effect changes 3.71; composition--effect changes 3.42; components
analysis--regression analysis 3.01 (p. 108). Template cliques dropped: journal masthead, census source lines.
Q-EG1 (p. 99) Kitagawa's two-factor form "involves an interaction term which is difficult to interpret."
Q-EG2 (p. 100) the general method "(c) does not involve any interaction terms, (d) gives results that are independent of the order in which
the factors are considered, and (e) needs the entire cross-classified data for the computation of each and every effect."
Q-EG3 (p. 104) "to find the effect of the change in one factor, holding the other factors constant at an average level, and, fortunately,
all such effects add up to the difference between the two crude rates."
Q-EG4 (p. 108) effects "do not necessarily imply any causal relationships. They simply indicate the nature of the association".
Consequence: hh_dasgupta_decomp.py v0.1 (two-factor kernel, DG1-DG4), see METHOD_NOTES ES.
### Kitagawa (1955) -- graph kit86a, full text (29 pages, pp. 1168-1194)
Seeds 'interaction; standardized rate; components; weights'. Lift: standardized rate 20.5 (p. 1174), interaction 10.6 (pp. 1181, 1185),
weights 3.28 (28 sentences). Q-EG5 (p. 1174) the crude-rate difference minus the standardised-rate difference "is a weighted average of
differences in their IJ-specific rates, with the IJ-composition of the standard population used as the weights" -- the within kernel of
Identity K in her words. Q-EG6 (p. 1172) Goldfield's "method of multiple standardization with allocation of interactions" is the lineage
that Das Gupta later shows Kitagawa's one-factor form to equal.
Grep list for the two papers (for hh_corpus_keyphrase v0.2 cohorts): rate effect; composition effect; interaction term; standardized rate;
order of factors; average level; components analysis.
### Corpus state
Both PDFs are attached in this session and converted here; they belong in literature/ as '1955 Kitagawa Components of a difference
between two rates.pdf' and '1978 Das Gupta General method of decomposing a difference between two rates.pdf' (TL copies them; the
GitHub connector takes text only). The genuine Lane (2022) and Kim (2020) PDFs are still to be placed in literature/ (EF).
### Wish list (APA 7)
1. Retherford, R. D., & Cho, L. J. (1973). Comparative analysis of recent fertility trends in East Asia. In IUSSP (Ed.), Proceedings of the
   17th General Conference (Vol. 2, pp. 163-181). Liege: IUSSP.  -- the order-dependent form Das Gupta replaces.
2. Kim, S.-Y., Bechle, M., Hankey, S., Sheppard, L., Szpiro, A. A., & Marshall, J. D. (2020). Concentrations of criteria pollutants in the
   contiguous U.S., 1979-2015. PLOS ONE, 15(2), e0228535.  -- the CACES error model for E3.
