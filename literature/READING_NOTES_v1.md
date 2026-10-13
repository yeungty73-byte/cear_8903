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

## G. Bullard, R. D. (2018 [1990]). Dumping in Dixie: Race, Class, and Environmental Quality. Routledge (3rd ed. reissue).  [tag ej86b]
Pages read this pass: 15, 16, 54, 78, 89, 104, 107, 121, 126, 150, 151, 154 (pp. 11 and 194 were a list of figures and endnotes).
Shelf fact: this PDF is OCR-only with a high error rate (`Touston', `Lhe', `Fnvironmental'); quotations below are corrected silently where the
intended word is unambiguous and marked [sic?] where it is not.

- p.15 -- Origin: Bean v. Southwestern Waste Management (1979), "the first lawsuit in the United States that charged environmental discrimination
  in waste-facility siting under the Civil Rights Act"; Houston is "the only major U.S. city that does not have zoning"; Northwood Manor was
  "over 82 percent" African American. Siting "was not random. Moreover, this was not a chicken-or-egg (which came first) problem. In all cases,
  the residential character of the neighborhoods had been established long before the industrial facilities invaded the areas."
  -> Sentence earned (8.6 and Sec. 3 identification): The temporal-order question -- whether the neighbourhood or the burden came first -- is the
     one Bullard settled by records search in Houston; here the ACS/decennial lineage of the four communities and the 2017-19 FRM pre-history
     at 0091 are the equivalent record (Bullard 2018, p. 15).
- p.16 -- Polluting industries "have generally followed the path of least resistance, which has been to locate in economically poor and
  politically powerless African American communities"; middle-income Black neighbourhoods "are confronted with many of the same land-use
  disputes"; "racial segregation is the dominant residential pattern".
  -> Sentence earned (Sec. 0): Income does not buy the way out of a freight corridor; segregation, not poverty alone, is the siting predictor
     Bullard documents (Bullard 2018, p. 16).
- p.54 -- Warren County PCB landfill, 1982: "more than 6,000 truckloads" of contaminated soil; "more than 414 protesters had been arrested";
  "the first time anyone in the United States had been jailed trying to halt a toxic waste landfill"; an EPA branch chief questioned the
  disposal method chosen over incineration or on-site neutralisation.
  -> Sentence earned (8.6, history row): The movement's founding episode was itself a truck-haul dispute -- the burden arrived by road -- which is
     the lineage the HH-for-EJ framing can claim directly (Bullard 2018, p. 54).
- p.78 -- Institute, WV: "fewer than 10 percent of the Institute plant workforce are local residents"; the unincorporated community "received no
  direct tax benefits from the plant"; Alsen, LA sits at the head of the "85-mile industrial corridor where one quarter of America's
  petrochemicals are produced", dubbed the "cancer corridor".
  -> Sentence earned (8.6, benefit side): A host community can carry the burden and receive neither the jobs nor the tax base; the CBA
     literature's "benefit" clauses exist because this asymmetry is typical (Bullard 2018, p. 78).
- p.89 -- Dispute-resolution mechanisms "fell into four categories": legislation (Houston ordinances only), governmental decision ("improved
  monitoring systems, upgrading safety and emergency programs, compliance with zoning codes and emission standards, and adjudication"),
  lawsuits (three communities; only Houston went to trial), and "private negotiation and bargaining" (Emelle, Alsen, Institute), whose
  concessions "may be viewed by community residents as 'selling-out'". West Dallas was "the only study area that was successful in forcing the
  polluting industry to completely shut down"; capacity reductions elsewhere "can be viewed as movement in a positive direction".
  -> Sentence earned (8.6, remedy taxonomy): Bullard's four remedy classes -- ordinance, administrative order, litigation, negotiated
     concession -- are the rows of the decision table, and "improved monitoring" is already one of them (Bullard 2018, p. 89).
- p.104 -- "Zoning, deed restrictions, and other 'protectionist' land-use devices have been ineffective in segregating industrial uses from
  residential uses, especially in low-income, minority, and older areas"; "those living nearby are hurt most ... since the adverse effects
  generally fall off with distance from the source". Survey: "three-fourths of the residents surveyed felt it was not fair"; "a majority
  (55 percent) ... felt that their community had been singled out".
  -> Sentence earned (Sec. 5 and 8.3): Distance-decay is the physical premise Bullard states in one clause and the paper estimates in
     Sec. 5's dispersion field; the two readings of the same fact should be set beside each other (Bullard 2018, p. 104).
- p.107 -- Of residents who felt singled out, "nearly two-thirds (63.4 percent) ... said it was because their neighborhood was black"; the two
  poorest communities (West Dallas, Emelle) gave more non-racial explanations -- jobs, lack of organisation, land values. "Compensation,
  economic incentives, and monetary inducements have been proposed ... The endorsement of trade-offs usually emanates from city leaders rather
  than from local citizens."
  -> Sentence earned (8.6): Compensation offers come from above; a remedy framed as a trade-off should be expected to be read as one by
     residents (Bullard 2018, p. 107).
- p.121 -- Definition: "Environmental racism refers to any policy, practice, or directive that differentially affects or disadvantages
  (whether intended or unintended) individuals, groups, or communities based on race or color." "Race has been found to be independent of class
  in the distribution of air pollution, contaminated fish consumption, location of municipal landfills and incinerators, abandoned toxic-waste
  dumps, cleanup of Superfund sites, and lead poisoning in children."
  -> Sentence earned (Sec. 0 and 8.6): The effect is defined on outcomes, "intended or unintended", which is why the paper's admissible
     statements are about measured differences and not about motive (Bullard 2018, p. 121).
- p.126 -- GAO 1983: "three-quarters of the offsite commercial hazardous-waste landfills in Region IV ... were located in predominately African
  American communities"; a decade later "all of the offsite commercial hazardous-waste landfills in the region were located in two mostly African
  American communities"; property values near incinerators "38 percent lower than the national average".
  -> Sentence earned (Sec. 0, regional frame): Georgia sits in EPA Region IV, the region whose landfill siting record started the federal
     inquiry (Bullard 2018, p. 126).
- pp.150-151 -- Alsen received an EPA technical assistance grant; West Dallas cleanup "36,000-40,000 cubic yards (roughly 1,800 truckloads)" of
  lead-contaminated soil, Superfund listing 1995; Houston: "not a single landfill, incinerator, or waste facility has been sited in Houston since
  the Whispering Pines landfill was built in 1978"; the city council "passed an ordinance regulating solid-waste-facility siting ... a prelude
  to zoning, in a city that takes pride in being the only major U.S. city without zoning".
  -> Sentence earned (8.6, remedy precedent): A single-purpose siting ordinance in an unzoned city is the closest precedent for a routing or
     idling ordinance addressed to one land-use class; the EPA TAG is the precedent for community-held technical capacity (Bullard 2018, pp. 150-151).
- p.154 -- Louisiana Energy Services uranium plant: Black share within one mile rose from 28.35 percent (78 candidate sites) to 63.74 percent
  (six sites) to "97.10 percent" at the chosen site; the two communities "were not even mentioned" in the NRC draft EIS; distributive costs not
  analysed included "noise, traffic, radioactive dust in the air and water, and dislocation by a road closure that connects the two
  communities".
  -> Sentence earned (Sec. 3 and 8.6): Site-screening sequences can be audited for drift in the exposed population at each cut -- the same test
     applies to a routing choice between alternative connector alignments; and traffic and a road closure were themselves recognised
     distributive costs under NEPA (Bullard 2018, p. 154).

## H. Still to read: UCC (2007) Toxic Wastes and Race at Twenty (ucc07, 14 pages on main); Corburn ch. 7 pp. 215-220 and Viscelli pp. 104-116,
275 from the v0.4.2 extracts now on main (commit 091c4eb).
