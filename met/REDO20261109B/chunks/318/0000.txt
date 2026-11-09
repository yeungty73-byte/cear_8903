## READING_NOTES GH -- 2026-10-20 (CEAR v1.0.32, turn 11) -- the graph and radius ran on the three papers; what they returned, and the one that failed

Iphar et al. 2024 (iph86b; graph_iph86b_stdout.txt, radius_iph86b_stdout.txt). 24 pages, 74 candidates, 58 nodes, 613 PMI edges. Lift
order: speed threshold 17.3 (one sentence, p.16), confidence 10.3 (p.19), conf 4.1 (12 sentences, the data-table column), berth 3.5,
quay 3.0, quays wharves 1.24. Top edges: concatenation--merge (4.42), conf--confidence (3.32), trajectory--vessel trajectory (2.97).
Radius 1.079 (median edge x 2): five phrases, one paragraph covers four of five -- the paragraph is s.4.2.1 p.16 (speed threshold, berth,
quay) already quoted in GE Q1; 'confidence' sits three pages later and is outside the radius, which is the tool saying the two ideas
(call detection; duration confidence) are separate paragraphs of the same method, as GE Q1 and Q2 recorded them.
Cheng et al. 2024 (chg86a). Radius 1.114, seven phrases, two paragraphs cover 7/7: median filter, auxiliary engine, stop point,
activity-based, activity-based bottom-up (0.25), bottom-up approach (0.27), points (0.30). Those two paragraphs are p.3 (data cleaning,
median filter) and p.4 Step 1 (stop points at 0.3 kn) -- GE Q5 and Q7.
Lee et al. 2020 (lee86a). Radius 0.974, seven phrases, one paragraph covers 7/7: emission factor, hotel, anchorage, maneuver, load factor,
cruise (0.38), auxiliary engine (0.40) -- the paragraph is s.3.2 and Table 5 p.9, GE Q8. The radius tool converged on the paragraph the
hand reading had chosen; that is the check the directive asked for, passed on three papers.
MarineCadastre dictionary (mcd86a). Failed twice over: (a) the text is a two-page table with no sentence punctuation, so each page is one
unit and PMI has nothing to count (0 edges); (b) hh_reading_graph v0.5.5 kept the protected phrases in the clique print and then lost all
but one of them in the merge branch -- a defect, fixed in patch_graph_v056 (witness and native test in METHOD GH). A data dictionary is
read by hand (GE Q11-Q12 stand); the graph is for prose.

Graph quotations are now in text_lit/graph/*_radius_v1.md for the three papers; GI quotes from those files directly.
