# READING_NOTES_v1.md -- CEAR v1.0.19. Page-anchored notes; each ends with the sentence it earns and the section it goes to.
# Rule (READING_PROGRAMME_v1.md): nothing attributed to a text enters the paper without a note here. Pages are the === p.N === markers
# of text_lit/, which are PDF page indices, not printed folios.

## Corburn, J. (2005) Street Science: Community Knowledge and Environmental Health Justice. MIT Press.  [text_lit/repo/literature/Street Science ... Corburn.txt]
Read 2026-10-12: part 1, pp. 1-20 (front matter, Introduction to the start of `Situating Street Science'). Parts 2-7 unread.
- p.14: `street science ... does not devalue science, but rather re-values forms of knowledge that professional science has excluded
  and democratizes the inquiry and decision-making processes.' The book's own definition of the term.
- p.15: knowledge is `co-produced'; `science and politics are interdependent, each drawing from the other in a dynamic iterative
  process' -- the Jasanoff/Wynne co-production frame he adopts (p.19).
- pp.17-18: the warning against romanticising local knowledge -- it `can sometimes lead to naive or even detrimental' decisions, and the
  `rediscovery' of local knowledge can `shift the burden of proof to resource-starved residents and exonerate the state's
  responsibility to protect the least well-off'. The limit is stated by the book's own advocate.
- p.18: the scaling-up problem: local knowledge is `very contextual, while policymaking tends to make general rules'; decision makers
  have not found ways to incorporate it into generalised policy.
- pp.18-19: deficit model (public ignorant, needs education) vs complementary model (citizens supply values, experts keep the
  technical) vs co-production (problem framing AND methods open to local knowledge). Street science is the third.
Sentences earned (8.6, 8.0.1):
  (i) The admissible-statement rule of S8 is the co-production frame made operational: the community names the polygons and the
      event (the CEAR street list, the opening date), the paper supplies the estimand and the test, and neither side's claim enters
      the table without the other's input [Corburn 2005, pp.14-15, 19].
  (ii) The paper's refusal to attribute the PM2.5 decrement to the connector until the route share is identified is the discipline
      Corburn asks of professionals, and the attribution of the SO2 record to a named mill is the discipline he asks of communities:
      the burden of proof is not shifted onto residents, and local knowledge is not asked to carry what instruments can measure
      [pp.17-18].  -- wording to be set in the build; the word in the last clause is to be replaced.
  (iii) The scaling-up problem (p.18) is why S8.6 states the decision for four named polygons and not for `the west side': the unit of
      the claim is the unit the community drew.
Open for parts 2-7: ch. 6 (`The Mapping of Local Knowledge') for how community maps entered an agency analysis -- the SAGIS polygons
and Kait's street list are our instance; ch. 7 for the justice framework the title promises.

## SAGIS Savannah Neighborhoods layer (pub.sagis.org OpenData/Community/MapServer/10), read 2026-10-12 from met/neighborhoods_sagis_v1.csv
106 polygons. The four communities exist under the layer's names: `Hudson Hill/Bayview' (0.90 km2; centroid 32.0906, -81.1231),
`Woodville' (1.69 km2; 32.0929, -81.1356), `Ogeecheeton/Dawes Avenue' (0.46 km2; 32.0586, -81.1270), `West Savannah' (1.27 km2;
32.0873, -81.1220). Centroid distances: Hudson Hill 0.67 km from AQS 1002 and 1.47 km from the International Paper mill; Woodville
0.56 / 1.70 km; West Savannah 0.86 / 1.83 km; Ogeecheeton 3.57 / 5.02 km. The og-hh separation (3.6 km, hh north) agrees with tab:geo.
Sentence earned (tab:geo, 8.6): the SO2 source attributed in 8.4.5 sits 1.5 km from the centroid of Hudson Hill and 1.7 km from
Woodville; the polygons are the community's own perimeters, not the paper's.

## E. Viscelli, S. (2016). The Big Rig: Trucking and the Decline of the American Dream. University of California Press.  [tag frt81]
Pages read this pass: 26, 42, 111, 125, 127, 128, 138, 186, 191, 257 (pp. 254, 256, 280, 281 were notes and index; dropped by v0.4.2).
Shelf fact: the text layer of this PDF holds every page twice (publisher text + an OCR layer with errors such as `cuarrER'); hh_pdf2txt
v0.2 should keep the first layer only. Quotations below are from the publisher layer.

- p.26 -- Contracting "allows carriers to pay the most productive drivers far less than they are worth for their labor and to shift much of
  the cost and risk of owning and operating a truck to them"; "we all pay the costs of trucking's dysfunctional labor market" -- training grants,
  and "inexperienced drivers operate less safely and efficiently ... more highway accidents, higher insurance costs, a[nd ai]r pollution".
  -> Sentence earned (8.1 and Sec. 0, carrier panel): The driver's routing and idling choices are made inside a pay structure that the driver
     did not set, so a routing remedy addressed to drivers alone addresses the wrong party; the carrier's dispatch and pay rules are the lever
     (Viscelli 2016, p. 26).
- p.42 -- Chapter map: contracting as "buying their own jobs"; third-party firms (labor research, recruiting, training, management) coordinate
  employers and "fundamentally structur[e] the employment relationship in much the same way that formal labor market institutions did".
  -> Sentence earned (8.1): Third-party intermediaries, not individual carriers, are where industry-wide operating norms are set -- the
     natural counterpart for a port-area routing or idling commitment (Viscelli 2016, p. 42).
- p.111 -- Dedicated hourly-paid work (Wal-Mart account): "$120 a day", "$11.32 per hour, roughly $1.80 or 19 percent more per hour worked";
  "most of the work was done during regular business hours"; "there is little point in rushing and cutting corners when you are paid by the
  hour, or when the work available to you is essentially fixed".
  -> Sentence earned (8.1, mechanism): Pay-by-the-mile rewards time saved on the road, pay-by-the-hour does not; the night-hour and
     cut-through routing the residents report is the behaviour per-mile pay selects for (Viscelli 2016, p. 111).
- p.125 -- After deregulation carriers "turned to contractors" for cheap labour and to avoid the risk of owning trucks; the decision to
  contract "is the outcome of labor market institutions that shape almost everything ... to favor employers".
  -> Sentence earned (8.1 background): The owner-operator form that dominates drayage is a post-1980 institutional product, not a natural
     market outcome (Viscelli 2016, p. 125).
- pp.127-128 -- Mid-1970s: a majority of owner-operators unionised; 33 percent owned more than one truck. By 1997: under 14 percent owned more
  than one truck, "90 percent of contractors received their payments through a permanent lease to haul freight exclusively for a single
  company"; "today contractors are paid a fixed rate per mile" and "are very unlikely to refuse loads" (pre-deregulation 75-80 percent were paid
  a share of load revenue and did turn loads down). "As many as two to three hundred thousand of long-haul TL trucking's roughly eight hundred
  thousand drivers" are contractors. Four carrier advantages begin with no employer-paid benefits or payroll contributions.
  -> Sentence earned (8.1): Exclusive single-carrier leases and per-mile pay mean the carrier, not the owner-operator, effectively chooses the
     load, the hour and the route; a commitment on routing must bind the lease-holder (Viscelli 2016, pp. 127-128).
- p.138 -- Contracting is sold "before they even learn to drive"; managers show drivers "the gross revenue of the load and drivers' pay";
  some firms convert by "eliminating employee positions"; Greatwide converts "about 55 percent of new employees into contractors when it
  acquires a fleet".
  -> No sentence for the paper; context for the Spring elective on labour markets.
- p.186 -- Carriers "outsourc[e] the management of workers" through third parties because "it is illegal for carriers to manage independent
  contractors"; the "business skills" taught "have nothing to do with ... maximizing the price they get for their services, and everything to do
  with being a better worker ... and learning to survive on less income". Prime's two-day ACE course: 15 percent better contractor profit,
  50 percent lower turnover.
  -> Sentence earned (8.1): Any operating rule aimed at contractors is in practice delivered through the carriers' third-party training and
     advisory channel, which is therefore the delivery route to name in a request (Viscelli 2016, p. 186).
- p.191 -- Percentage pay re-introduced after the recession "because freight that's marginal has weak margins ... they'd rather have everything
  variable, so the driver made less"; ATBS "provid[es] the benchmarking data companies need to set compensation rates that reduce competition
  for labor and driver turnover".
  -> Sentence earned (8.1): Benchmarking services coordinate pay across carriers; the same channel could carry a shared detention or
     off-peak-gate norm if one existed (Viscelli 2016, p. 191).
- p.257 (note 5) -- UMTIP data: median owner-operator earns "about 8.6 percent (rather than 1 percent) less per mile than the median company
  driver" after FICA; excluding contractors who employ another driver, "the median contractor then earns 16 percent less per mile".
  -> Sentence earned (8.1, number): The per-mile earnings penalty of contracting is of order 9-16 percent in the UMTIP sample, which is the scale
     of margin a detention or routing requirement would have to respect to be adopted (Viscelli 2016, p. 257 n. 5).

## F. Still to read (extracts on main): Bullard (ej86b, 14 pages), UCC 2007 (ucc07, 14 pages). Corburn ch. 7 and Viscelli chs 2 and 4
(working conditions, HOS, detention at docks) to be re-extracted under v0.4.2 with --question "detention;dock;wait;unpaid;hours of service".
