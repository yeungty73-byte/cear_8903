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

## A. Corburn, J. (2005). Street Science: Community Knowledge and Environmental Health Justice. MIT Press.  [tag ej86]  -- RESTORED 2026-10-13
(This section and B-D were written at 14:40 CDT and did not reach the file; the Corburn pt-1 notes above them are the earlier 2026-10-12 pass.)
Pages read this pass: 8 (contents), 15, 30, 32, 35, 87, 223. Pages 269-278 were index (extractor defect, fixed in v0.4.2).

- p.15 -- Residents "drawing on their firsthand experience -- here called local knowledge -- ... are engaging in their own brand of science";
  scientific knowledge is "always 'co-produced'; science and politics are interdependent, each drawing from the other in a dynamic iterative
  process"; the book offers "a framework for street science that fuses local and professional knowledge with the aim of achieving
  environmental health justice".
  -> Sentence earned (8.6 opening): The admissible-statements table is a co-production instrument in Corburn's sense: receptor placements, the
     storm mask and the perimeter-street request came from residents; the model says which of their statements the measurements support (p. 15).
- p.30 -- Four Brooklyn episodes (subsistence fish diets, asthma, childhood lead, local air sources); street science "is not one practice but a
  set of diverse practices"; EPA's Cumulative Exposure Project pilot used a "default urban diet" and residents "reacted in shock".
  -> Sentence earned (8.6): A default exposure profile is itself a modelling choice a community can contest; Sec. 1's state line and the
     weather-conditional source split are where that contest is possible here (p. 30).
- p.32 -- El Puente CHWs "helped design and perform the health surveys"; Williamsburg Bridge: residents measured lead dust and blood lead, "sued
  the city to stop the sandblasting"; the State Supreme Court ordered a review and the settlement funded "a team of health experts, chosen by
  WABBA".
  -> Sentence earned (8.6, remedy row): A community-chosen technical team funded by settlement is a documented remedy form; it is the model for
     an "independent reviewer" row in the CEAR request (p. 32).
- p.35 -- Chapter map; Ch. 7 on "how street science confronts inequitable distributions of power in the science-policymaking process".
  -> Navigation only; Ch. 7 pages 215-220 are now in the v0.4.2 extract on main.
- p.87 -- Distributive justice: "the disproportionate public-health and environmental hazards, and lack of environmental benefits ... borne by
  people of color and those with lower incomes"; local knowledge asks "who are the persons at risk, not just what level of risk is ultimately
  acceptable"; the local/professional boundary is "porous".
  -> Sentence earned (8.6 and Sec. 0): tab:pool answers Corburn's first question (who is at risk, by sector and wind regime) before the regulatory
     one, which is why the paper reports sign and size under every check rather than an exceedance count (p. 87).
- p.223 -- El Puente moved to a physician "cultural competency" programme when surveys showed trust, not access, drove care; "taking short-term
  precautionary actions that build toward broad policy changes"; street science "is no panacea" and "should be scrutinized and viewed as
  partial"; the State's role is "enabling, facilitating, supporting, and responding to local initiatives".
  -> Sentence earned (8.6, decision rule): separate short-horizon precautionary actions (routing, idling, gate hours) the evidence already supports
     from long-horizon claims that need the pending administrative data, and say so in those terms (p. 223).

## B. Gross, J., LeRoy, G. and Janis-Aparicio, M. (2005). Community Benefits Agreements: Making Development Projects Accountable.
Good Jobs First / California Partnership for Working Families.  [tag cba86; file cba2005final]
Pages read: 13, 17, 43, 49, 51, 63, 73, 75-76, 92, 93, 112, 114, 120, 121.

- p.13 -- "We strongly recommend that a CBA be incorporated into any development agreement ... so that the CBA becomes enforceable by the
  government entity that is subsidizing the development"; it "should remain a separate, enforceable agreement between the developer and the
  community groups"; negotiated "before the development agreement is executed". Benefits listed include "environmentally-beneficial changes in
  major airport operations" and "traffic management rules".
  -> Sentence earned (8.6, instrument row): Operational commitments -- traffic management, hours, idling -- are an established CBA content class;
     the two-contract structure makes them enforceable by both the community and the subsidising authority (p. 13).
- p.17 -- Monitoring and enforcement provisions; successor/contractor/tenant binding; "a defined term of years". Staples CBA (2001): 30+ groups,
  subsidy up to $150 million, a residential parking programme for surrounding neighbourhoods.
  -> Sentence earned (8.6): Monitoring and term clauses are the CBA analogue of the paper's clock discipline; Staples shows a neighbourhood
     traffic/parking commitment inside a CBA (p. 17).
- p.43 -- NoHo Commons: 75% living-wage goal, biannual reports, $10,000 penalty per missed two-year period, small-business exemption.
  -> Sentence earned (8.6): a measured proportion, a reporting cadence and a modest penalty -- quantity, cadence, consequence each written down --
     is the template for an idling or air-quality commitment (p. 43).
- p.49 -- "The most common complaint ... regarding targeted hiring programs is a lack of enforcement"; many programs "lack any monitoring or
  enforcement provisions whatsoever".
  -> Sentence earned (8.6, caution): without a named monitor and a reporting duty a commitment is a statement of intent; the remedy rows therefore
     name the data stream that would show compliance (p. 49).
- p.51 -- Enforceability needs clear terms and "who will monitor the program and ... how it will be enforced"; neighbourhood-specific preferences
  must be "carefully and narrowly designed ... with detailed findings regarding the need".
  -> Sentence earned (8.6): a geographically targeted commitment is more defensible when tied to documented need in a defined area -- tab:geo, the
     SAGIS polygons and the ACS block-group table supply that for the four communities (p. 51).
- p.63 -- Housing and community-facility commitments; Staples' revolving loan fund.  -> No sentence (out of scope).
- p.73 -- "A clearly defined time frame" for every benefit; reports "no less frequent than once a year ... publicly available ... due by a
  particular date"; "reports need to be verifiable, and complaints need to be investigated".
  -> Sentence earned (8.6 and 9): the pending-data register follows the same logic -- a public report, a due date, a verification route (p. 73).
- pp.75-76 -- Right "to ask for a court order"; developers "cannot escape by paying money damages"; correction period; dispute-resolution
  system; "the core principle of a CBA is that each side's commitments are legally enforceable by the other side".
  -> Sentence earned (8.6): reciprocal enforceability is the defining property; a monitoring-only MOU is not a CBA in this sense (pp. 75-76).
- p.92 -- San Jose 2003: commitments as a "legally binding attachment to the project's development agreement", enforceable by the coalition as
  "third-party beneficiary"; Marlton Square 2002 incorporated into the master agreement.
  -> Sentence earned (8.6): third-party-beneficiary status is how a community organisation enforces terms it did not sign with the city (p. 92).
- p.93 -- SunQuest Industrial Park CBA (Oct 2001, Valley Jobs Coalition / LAANE), 33-acre industrial project: "limitations on truck traffic and
  truck idling", community review of design, $150,000 neighbourhood fund.
  -> Sentence earned (8.6, freight precedent): an industrial-park CBA has already written truck-traffic and idling limits as enforceable terms --
     the closest documented template for a terminal-adjacent neighbourhood (p. 93).
- pp.112, 114 -- Staples First Source Hiring Policy: three-week / five-day exclusive windows; 50% six-month goal deemed compliance; quarterly
  employer reports, annual aggregate to the City with a copy to the Coalition; five-year term; meet-and-confer then City enforcement.
  -> Sentence earned (8.6): the reporting ladder -- quarterly to the operator, annual aggregate to the authority with a copy to the community -- is
     the cadence an air-quality or routing commitment should borrow (pp. 112-114).
- pp.120-121 -- NoHo living-wage section: measured each 1 January, reported biannually; two consecutive years below 75% triggers meet-and-confer;
  $10,000 per period; 45-day notice before any lease.
  -> Sentence earned (8.6): advance notice before a binding commercial decision is a no-cost procedural benefit; the analogue is notice to the
     communities before a routing or gate-hour change (pp. 120-121).

## C. (superseded by F/H above)   ## D. Shelf facts recorded while reading
- `2022 Historical redlining ...` and `2022 Global Endeavors ...` are byte-identical texts; the redlining PDF is mis-saved.
- 1987TO~1.txt (Toxic Wastes and Race 1987) has no text layer; OCR before ucc1987 is read.
- Kuo (2018, UCI MS thesis) cites Giuliano & O'Brien 2007 (AB 2650: no measured emission reduction) and Panis & Beckx 2007 (night-shifted
  trucking raises exposure under a stable boundary layer) -- 8.1 / 8.4.4 sentences once their own pages are noted.

## I. Bullard, R. D., Mohai, P., Saha, R. and Wright, B. (2007). Toxic Wastes and Race at Twenty 1987-2007. United Church of Christ Justice and
Witness Ministries.  [tag ucc07]   Chapter 4 principal author Robin Saha.
Pages read: 6 (list of figures), 11, 12, 17, 65, 67, 68, 74, 76, 78, 80, 168, 170, 171.

- p.11 -- First national study to use "2000 Census data and distance-based methods"; "more than nine million people (9,222,000)" live within
  3 km (1.8 mi) of the nation's 413 commercial hazardous waste facilities; host neighbourhoods are "56% people of color whereas non-host areas
  are 30%"; African American, Hispanic/Latino and Asian/Pacific Islander shares 1.7, 2.3 and 1.8 times greater; poverty 18% vs 12%.
  -> Sentence earned (Sec. 3 and 8.6): the host/non-host contrast at a fixed radius is the EJ literature's standard design; the paper's
     sector-by-wind contrast is the same design with the wind rose supplying the radius (p. 11).
- p.12 -- Metropolitan areas hold four of five facilities; host 57% vs 33% people of colour; "105 of the 149 metropolitan areas with
  facilities (70%)" show disparities; "race continues to be a significant and robust predictor ... when socioeconomic factors are taken into
  account"; clustered-facility neighbourhoods 69% vs 51%; Region 4 (Southeast) 54% vs 30%.
  -> Sentence earned (Sec. 0): Georgia's EPA Region 4 host neighbourhoods are 54% people of colour against 30% elsewhere; Savannah's west side
     sits inside that regional pattern, not apart from it (p. 12).
- p.17 -- Warren County 1982: "more than 500 arrests"; the protests "put 'environmental racism' on the map"; the 1987 report "found race to be
  the most potent variable in predicting where these facilities were located -- more powerful than household income, the value of homes and the
  estimated amount of hazardous waste generated by industry"; the 1994 revisit: people of colour "47 percent more likely" to live near a facility.
  -> Sentence earned (8.6 history row): the quantitative EJ claim has from the start been a comparison of predictors, race against income and
     housing value, not a single exposure number (p. 17).
- p.65 -- Distance-based methods "count persons living within the same proximity to each hazardous waste facility as part of the impacted
  population", unlike unit-hazard coincidence (tract or ZIP containing the site).
  -> Sentence earned (Sec. 3): unit-hazard coincidence is the aggregation error our block-group-to-receptor assignment (hh_site_to_bg) avoids by
     construction (p. 65).
- p.67 -- 413 facilities, 1999 operations matched to 2000 Census; "areal apportionment" to circular host neighbourhoods of 1, 3 and 5 km;
  results "very consistent regardless of the radius"; aggregates are population sums over all host neighbourhoods, not averages of
  neighbourhoods; disparity defined as host share > non-host share; Hispanic treated as a racial disparity "for convenience".
  -> Sentence earned (Sec. 3 and 5): radius-robustness across 1/3/5 km is the EJ precedent for the paper's own sector-width sensitivity; and the
     population-weighted aggregate, not the neighbourhood mean, is the quantity to report (p. 67).
- p.68 -- Host neighbourhoods "more than 870 persons per square kilometer" vs 30 in non-host areas; 83% of facilities in metropolitan areas;
  Table 4.1 shows 1990 and 2000 side by side.
  -> Sentence earned (Sec. 4): density of the exposed population, not just its composition, is a reported quantity; tab:geo should carry it (p. 68).
- p.74 -- States with majority people-of-colour host neighbourhoods include Georgia; disparities significant in 32 states; African American
  disparities in 38 of 44 states (24% vs 11%).
  -> Sentence earned (Sec. 0): Georgia is named among the majority-people-of-colour host-neighbourhood states (p. 74).
- p.76 -- Racial disparities "more prevalent and extensive than socioeconomic disparities"; the metropolitan-only comparison is "more
  conservative"; mean household income and housing value in host neighbourhoods about 20% lower; significant at 0.001.
  -> Sentence earned (Sec. 7): the conservative comparison -- restricting the control set to the same metropolitan area -- is the EJ analogue of the
     paper's within-city control sectors (p. 76).
- p.78 -- Six metropolitan areas hold half of all people of colour near facilities; multivariate: all race variables "highly significant
  independent predictors ... (at the 0.000 level)"; mean income and blue-collar share also significant; housing value significant "in an
  unexpected direction".
  -> Sentence earned (Sec. 7): the sign reversal on housing value is the kind of result the paper's own check table must report rather than
     drop (p. 78).
- p.80 (notes 7, 9) -- 49 clustered-facility neighbourhoods (42 with two, 5 with three, 1 with four, 1 with six); a parallel analysis restricted
  to SIC 4953 / NAICS 562211 landfills and incinerators "very closely parallel" the main results.
  -> Sentence earned (8.3): clustering -- overlapping 3-km buffers -- is treated as its own exposure class; the terminal, the mill and the
     interstate are a cluster in that sense (p. 80).
- p.168 -- Conclusions: "many of these problems could be eliminated if current environmental, health, housing, land use and civil rights laws
  were vigorously enforced in a nondiscriminatory way"; the movement "redefined environmental protection as a basic right".
  -> Sentence earned (8.6): enforcement of existing law, not new law, is the first remedy class the report names (p. 168).
- pp.170-171 -- "Race matters ... Place matters"; people of colour "now comprise a majority in neighborhoods with commercial hazardous waste
  facilities, and much larger (more than two-thirds) majorities ... with clustered facilities"; AP 2005: African Americans "more than twice as
  likely as white Americans to live in neighborhoods where air pollution seems to pose the greatest health danger"; "unequal protection ...
  they can expect different responses from the government when it comes to remediation".
  -> Sentence earned (Sec. 0 and 8.6): the two UCC findings the paper inherits are composition (who lives in the host area) and response (what
     the authority does once asked); the pending-data register measures the second (pp. 170-171).

## J. Corburn (2005), chapter 7 pages from the v0.4.2 extract (main 091c4eb).  [tag ej86]
Pages read: 218 (end), 220, 223 (already noted in A). Page 276 is the index again: the running-head filter removed the word `Index' before the
standalone test could see it -- fixed in v0.4.3 (block below).

- p.218 -- Granovetter's weak ties: "when organizations are tightly coupled and interact frequently, ideas and information are recirculated";
  "weak ties ... offers a greater possibility for new information to be passed between groups"; "street scientists should explore the weak
  ties in their networks to form the broad-based coalitions needed to link local knowledge with global struggles". The Watchperson Project
  "tied the dietary aspect of the community-exposure-assessment project to larger discussions about cumulative-risk assessment".
  -> Sentence earned (8.6): the CEAR request to Kait and Russ, the GPA documentation request and the 511GA/AQS public pulls are weak ties in
     Granovetter's sense -- channels outside the community's usual network through which new information arrives (Corburn 2005, p. 218).
- p.220 -- "Street science is more likely to confront professional power when an intermediary or entrepreneur -- an institution or agent who
  can champion and translate local information in professional terms -- is present"; intermediaries "do not speak for local people, but merely
  work to increase the 'standing' of what they have described"; they need "a 'double consciousness,' of both the local and professional
  understanding", and can be thought of as "boundary spanners". Local knowledge "is unlikely to be influential ... unless it has an explicit
  link to other social-justice struggles".
  -> Sentence earned (8.6 and Sec. 0): this paper's role is the intermediary's -- it does not speak for Hudson Hill, it raises the standing of
     what residents have described by stating which of their claims the measurements support, in the professional register those claims
     must enter (Corburn 2005, p. 220).

## K. Viscelli (2016), working-conditions pages from the v0.4.2 extract (main 091c4eb).  [tag frt81]
Pages read: 104, 107, 111 (noted in E), 112.

- p.104 -- "A 1999 survey found that dry van drivers spent an average of 33.5 hours per week waiting for loads or loading and unloading. The
  average driver spent two hours waiting to load or unload per stop, 1.1 hours per stop loading, and 1.2 hours per stop unloading. For the
  typical pay-per-mile driver nearly all of this time is unpaid." Customers "may deliberately delay the delivery of loads to use a trucker's
  trailer as free storage space"; large shippers "can systematically turn trucking companies' trailers and the unpaid time of truck drivers into
  free additional warehouse capacity".
  -> Sentence earned (8.1, the detention number): roughly two hours of unpaid waiting per stop is the baseline against which any gate-time or
     appointment commitment at the terminal is judged by the people who bear it; a routing rule that adds minutes to a trip competes with that
     figure (Viscelli 2016, p. 104).
- p.107 -- "Daily regular violations of HOS are both justified and a routine part of doing the job"; drivers' rule of thumb divides miles by
  sixty, whereas "in a typical week I averaged roughly 40 mph" of true work speed; "in a typical rotation I would log less than 65 percent of the
  hours I worked"; "drivers don't log waiting time as they should, as 'on duty not driving' ... I never met an experienced trucker paid by the
  mile who did so"; "a typical driver stops counting time as 'on duty driving' the minute he is off public roads".
  -> Sentence earned (8.1 and Sec. 4): hours-of-service logs under-record off-road time by design of the pay system, so any dwell or idling
     estimate built from logs is a lower bound; the GPS/Drakewell and gate records are the instruments that see what the log omits
     (Viscelli 2016, p. 107).
- p.112 -- Less experienced drivers "never questioned the pay-by-mile system"; experienced drivers "see pay by mile as the critical problem"
  and "reject the miles game. They don't want more miles, they want better wages and consistent schedules".
  -> Sentence earned (8.1 and 8.6): a consistent-schedule commitment (fixed gate windows, predictable appointment slots) is what experienced
     drivers say they want; it is also what reduces night and cut-through traffic, so it is a joint-gain term rather than a cost imposed on
     carriers (Viscelli 2016, p. 112).

## L. Reading status after this pass
Noted: Corburn (A, J), CBA 2005 (B), Viscelli (E, K), Bullard (G), UCC 2007 (I). Shelf facts (D). Not yet noted: the freight papers (2004 drayage
survey, 2007 gate appointments, 2008 Houston diesel, Kuo 2018, Jason's Law), the dispersion set (AERMOD 2005, Schulte & Venkatram, Workbook 1970),
Southerland 2023 and Mohai & Lee 2026. The 8.6 draft can proceed from A, B, G, I, J; 8.1 from E and K plus the freight papers.

## M. Schulte, N. and Venkatram, A. (2018). Urban Transportation and Air Pollution. Elsevier.  [tag disp83]  (bib key schulte2018)
Pages read this pass (v0.4.3 extract, part 1): 17, 87, 89, 95, 97, 103, 104, 112. Page 108 was the chapter-4 reference list (kept because it
is the bibliography the paper already leans on: Snyder et al. 2013, Venkatram et al. 2013, Venkatram & Horst 2006, Heist et al. 2009,
Finn et al. 2010, Schulte et al. 2014). Part 2 (pp. 117-141, street canyons) is the next read.

- p.17 -- Chapter map: Ch. 3 derives "the vertical and horizontal spreads of a pollutant plume dispersing in the surface boundary layer"
  as "a prerequisite for understanding the formulation of plume spreads in models such as AERMOD (Cimorelli et al., 2005) and RLINE
  (Snyder et al., 2013; Venkatram et al., 2013)"; Ch. 4 covers highways, barriers and depressed roads; Ch. 6 gives "simple models" at city scale.
  -> Sentence earned (8.3): the kernel in tools/hh_dispersion.py is RLINE-form, so the spread equations it uses are those of Ch. 3, and the
     book is the citation for them rather than the model documentation alone (Schulte & Venkatram 2018, p. 17).
- p.87 -- Each lane is "a line source"; vehicle wakes add an initial vertical spread, sigma_z,hwy^2 = h_0^2 + sigma_z^2 (Eq. 4.8) with h_0
  "approximately ... the height of the vehicles", because "the standard plume spread equations may be unrealistically small" very close
  to the road. Under low wind "horizontal meandering of the wind spreads the plume over large azimuth angles, which leads to concentrations
  at receptors upwind relative to the vector averaged wind direction"; regulatory models assume 360-degree spread near zero wind.
  -> Sentence earned (8.3 and Sec. 5): the initial vertical spread of order vehicle height is a stated model term, not a tuning constant;
     and meander at low wind is the physical reason the paper treats calm hours and sector labels separately (p. 87).
- p.89 -- U is evaluated at the mean plume height by iteration (Eq. 4.14-4.15). Evaluation: the 1:150 wind-tunnel six-lane highway (Heist
  et al. 2009) and the Idaho Falls SF6 tracer line source "positioned 1 m above ground level" (Finn et al. 2010); "observations remain
  within a factor of two of the model estimates", "very little bias ... very good correlation".
  -> Sentence earned (8.3, uncertainty): factor-of-two agreement on a flat-terrain tracer release is the documented accuracy of the model
     family the kernel belongs to; the paper's own bridge misfit (orders of magnitude across stability) is therefore not a property of
     the model family but of its surface-layer inputs (p. 89).
- p.95 -- Downwind-barrier model: the height of maximum concentration H_p = H + sigma_zB (Eq. 4.23); upwind-barrier model; "the length of
  the recirculation zone behind the barrier is about 6 barrier heights", shortened to 4 when barriers stand on both sides; the flow in the
  recirculation zone "is directed toward the upwind barrier close to the highway surface".
  -> Sentence earned (8.3 and 8.6, measures table): a roadside barrier's effect is a geometry of a few barrier heights; for a connector in
     cut or behind a wall, the near-road receptor can sit inside a recirculation zone rather than downwind of a line source (p. 95).
- p.97 -- Emissions inside the recirculation zone are modelled as "a line source located on the upwind barrier at half the height of the
  barrier" (Eq. 4.24 is the infinite-line form with ground reflection); sources outside contribute directly. Depressed roadways: few studies.
  -> Sentence earned (8.3): the paper's treatment of the connector's elevated and depressed segments as line sources at modified heights has
     a stated precedent and a stated equation (p. 97).
- pp.103-104 -- Sacramento field study, June 2016: downstream of a solid-plus-vegetation barrier sigma_w was "25% smaller" and the average
  concentration "13% lower" than behind a solid barrier; the model fits by scaling u_* by the sigma_w ratio and raising the effective wall;
  "over 90% of the model estimates were within a factor of two ... although the correlation was poor". Summary: sigma_z U "varies linearly
  with distance", so sigma_z = h_0 + sigma_w x / U, "the surface wind speed, U, needs to be measured" near the road.
  -> Sentence earned (Sec. 4 and 8.3): sigma_w and a near-road U are the two inputs the simple model needs and the two the KSAV archive does
     not supply at the receptor -- which is the precise content of the AERMET/AERMINUTE request in tab:pending (pp. 103-104).
- p.112 -- AERMOD treats buildings "at the neighborhood and city scale" through population-based urban heat flux; PRIME "is designed for
  isolated point sources near single buildings and thus is not applicable to ... roadway emissions at the street scale"; street-canyon
  models (OSPM) resolve 10-100 m.
  -> Sentence earned (8.3): the hh and og receptors are street-scale; the paper's flat-terrain kernel is the right family for I-516 and the
     connector but not for the residential grid itself, which is the scale a street-canyon model would address (p. 112).

## N. Federal Highway Administration (2015). Jason's Law Truck Parking Survey Results and Comparative Analysis. U.S. Department of Transportation.  [tag frt81b; bib key fhwa_parking2019 in the current TeX should be audited before a prose citation]
Pages read this pass: 6, 13, 18, 32, 33, 65, 73, 89. Pages 65 and 73 are figure pages; retained only for their labels of hourly/daily
unofficial-parking distributions.

- p.6 -- MAP-21 section 1401 directs DOT to evaluate each state's capacity for adequate commercial-vehicle parking, assess truck volume,
  and develop adequacy metrics. Shortages coincide with projected truck growth, limited capacity information, delivery-window and rest-period
  constraints; the survey joins state DOTs, safety officials, truck drivers, logistics personnel, and truck-stop operators.
  -> Sentence earned (8.1): Parking is not an amenity separate from the freight system; federal design treats parking capacity, volumes,
     information, delivery windows and required rest as one operating problem (FHWA 2015, p. 6).
- p.13 -- FHWA's prior work found demand underserved by supply; the NTSB finds parking adequacy, availability information and hours primary
  challenges and says the full supply chain belongs in the discussion because it affects schedules and routing. Drivers park on shoulders,
  ramps or vacant lots when official parking is unavailable.
  -> Sentence earned (8.1 and 8.6): A connector-end rest/staging measure must be designed with carriers, drivers, facilities and dispatch,
     not as a roadside restriction alone; otherwise the restriction relocates rather than resolves the shortage (FHWA 2015, p. 13).
- p.18 -- Congestion lowers productivity while HOS and physical rest needs are time-, not distance-based; congestion therefore increases rest
  area/service-area demand. Shoulder/ramp parking creates entry/exit speed-mismatch risk; enforcement faces a dilemma because waking a driver
  who must comply with HOS but has nowhere safe to park can increase danger.
  -> Sentence earned (8.1): Any route restriction that consumes minutes rather than miles raises parking demand under HOS; enforcement without
     a safe alternative turns a compliance requirement into a safety hazard (FHWA 2015, p. 18).
- pp.32-33 -- Adequacy requires consultation with DOTs, drivers and dispatchers, private stop operators and safety enforcement; each observes a
  different slice of the shortage. The six survey instruments record public/private supply, unofficial-location demand, hourly/weekly/monthly
  demand, and driver/logistics experience; states vary sharply in the data they possess.
  -> Sentence earned (8.6, monitoring row): The CBA-style monitoring table should join exactly these constituencies and report both official
     capacity and unofficial parking by time of day; a single traffic count cannot measure parking adequacy (FHWA 2015, pp. 32-33).
- p.89 -- State and stakeholder responses identify shortages on shoulders, ramps, local streets and commercial areas; they correlate with major
  truck corridors, peak late-night to late-morning activity, weekday maxima and year-round activity. Operators emphasise driver communication
  on locations and amenities; officials emphasise the diversity of truck operations, drivers and equipment and public-private opportunities.
  -> Sentence earned (8.1 and 8.6): The measure is not simply ``add spaces'': it is a timed, communicated, operation-specific supply of safe
     rest/staging, with public and private sites both counted (FHWA 2015, p. 89).

## O. Next reads
CAAP 2017 (3 parts): interventions and implementation; Pulugurtha 2008 (2): land-use/conformity; Workbook 1970 (2): dispersion register;
Schulte & Venkatram part 2: street canyon. Small whole papers follow: Giuliano & O'Brien 2007, Monaco & Grobar 2004, Houston 2008,
Kuo 2018, Southerland 2023, Mohai & Lee 2026.

## N. Federal Highway Administration (2015). Jason's Law Truck Parking Survey Results and Comparative Analysis. U.S. Department of Transportation.  [tag frt81b; bib key fhwa_parking2019 in the current TeX should be audited before a prose citation]
Pages read this pass: 6, 13, 18, 32, 33, 65, 73, 89. Pages 65 and 73 are figure pages; retained only for their labels of hourly/daily
unofficial-parking distributions.

- p.6 -- MAP-21 section 1401 directs DOT to evaluate each state's capacity for adequate commercial-vehicle parking, assess truck volume,
  and develop adequacy metrics. Shortages coincide with projected truck growth, limited capacity information, delivery-window and rest-period
  constraints; the survey joins state DOTs, safety officials, truck drivers, logistics personnel, and truck-stop operators.
  -> Sentence earned (8.1): Parking is not an amenity separate from the freight system; federal design treats parking capacity, volumes,
     information, delivery windows and required rest as one operating problem (FHWA 2015, p. 6).
- p.13 -- FHWA's prior work found demand underserved by supply; the NTSB finds parking adequacy, availability information and hours primary
  challenges and says the full supply chain belongs in the discussion because it affects schedules and routing. Drivers park on shoulders,
  ramps or vacant lots when official parking is unavailable.
  -> Sentence earned (8.1 and 8.6): A connector-end rest/staging measure must be designed with carriers, drivers, facilities and dispatch,
     not as a roadside restriction alone; otherwise the restriction relocates rather than resolves the shortage (FHWA 2015, p. 13).
- p.18 -- Congestion lowers productivity while HOS and physical rest needs are time-, not distance-based; congestion therefore increases rest
  area/service-area demand. Shoulder/ramp parking creates entry/exit speed-mismatch risk; enforcement faces a dilemma because waking a driver
  who must comply with HOS but has nowhere safe to park can increase danger.
  -> Sentence earned (8.1): Any route restriction that consumes minutes rather than miles raises parking demand under HOS; enforcement without
     a safe alternative turns a compliance requirement into a safety hazard (FHWA 2015, p. 18).
- pp.32-33 -- Adequacy requires consultation with DOTs, drivers and dispatchers, private stop operators and safety enforcement; each observes a
  different slice of the shortage. The six survey instruments record public/private supply, unofficial-location demand, hourly/weekly/monthly
  demand, and driver/logistics experience; states vary sharply in the data they possess.
  -> Sentence earned (8.6, monitoring row): The CBA-style monitoring table should join exactly these constituencies and report both official
     capacity and unofficial parking by time of day; a single traffic count cannot measure parking adequacy (FHWA 2015, pp. 32-33).
- p.89 -- State and stakeholder responses identify shortages on shoulders, ramps, local streets and commercial areas; they correlate with major
  truck corridors, peak late-night to late-morning activity, weekday maxima and year-round activity. Operators emphasise driver communication
  on locations and amenities; officials emphasise the diversity of truck operations, drivers and equipment and public-private opportunities.
  -> Sentence earned (8.1 and 8.6): The measure is not simply ``add spaces'': it is a timed, communicated, operation-specific supply of safe
     rest/staging, with public and private sites both counted (FHWA 2015, p. 89).

## O. Next reads
CAAP 2017 (3 parts): interventions and implementation; Pulugurtha 2008 (2): land-use/conformity; Workbook 1970 (2): dispersion register;
Schulte & Venkatram part 2: street canyon. Small whole papers follow: Giuliano & O'Brien 2007, Monaco & Grobar 2004, Houston 2008,
Kuo 2018, Southerland 2023, Mohai & Lee 2026.

## N. Federal Highway Administration (2015). Jason's Law Truck Parking Survey Results and Comparative Analysis. U.S. Department of Transportation.  [tag frt81b; bib key fhwa_parking2019 in the current TeX should be audited before a prose citation]
Pages read this pass: 6, 13, 18, 32, 33, 65, 73, 89. Pages 65 and 73 are figure pages; retained only for their labels of hourly/daily
unofficial-parking distributions.

- p.6 -- MAP-21 section 1401 directs DOT to evaluate each state's capacity for adequate commercial-vehicle parking, assess truck volume,
  and develop adequacy metrics. Shortages coincide with projected truck growth, limited capacity information, delivery-window and rest-period
  constraints; the survey joins state DOTs, safety officials, truck drivers, logistics personnel, and truck-stop operators.
  -> Sentence earned (8.1): Parking is not an amenity separate from the freight system; federal design treats parking capacity, volumes,
     information, delivery windows and required rest as one operating problem (FHWA 2015, p. 6).
- p.13 -- FHWA's prior work found demand underserved by supply; the NTSB finds parking adequacy, availability information and hours primary
  challenges and says the full supply chain belongs in the discussion because it affects schedules and routing. Drivers park on shoulders,
  ramps or vacant lots when official parking is unavailable.
  -> Sentence earned (8.1 and 8.6): A connector-end rest/staging measure must be designed with carriers, drivers, facilities and dispatch,
     not as a roadside restriction alone; otherwise the restriction relocates rather than resolves the shortage (FHWA 2015, p. 13).
- p.18 -- Congestion lowers productivity while HOS and physical rest needs are time-, not distance-based; congestion therefore increases rest
  area/service-area demand. Shoulder/ramp parking creates entry/exit speed-mismatch risk; enforcement faces a dilemma because waking a driver
  who must comply with HOS but has nowhere safe to park can increase danger.
  -> Sentence earned (8.1): Any route restriction that consumes minutes rather than miles raises parking demand under HOS; enforcement without
     a safe alternative turns a compliance requirement into a safety hazard (FHWA 2015, p. 18).
- pp.32-33 -- Adequacy requires consultation with DOTs, drivers and dispatchers, private stop operators and safety enforcement; each observes a
  different slice of the shortage. The six survey instruments record public/private supply, unofficial-location demand, hourly/weekly/monthly
  demand, and driver/logistics experience; states vary sharply in the data they possess.
  -> Sentence earned (8.6, monitoring row): The CBA-style monitoring table should join exactly these constituencies and report both official
     capacity and unofficial parking by time of day; a single traffic count cannot measure parking adequacy (FHWA 2015, pp. 32-33).
- p.89 -- State and stakeholder responses identify shortages on shoulders, ramps, local streets and commercial areas; they correlate with major
  truck corridors, peak late-night to late-morning activity, weekday maxima and year-round activity. Operators emphasise driver communication
  on locations and amenities; officials emphasise the diversity of truck operations, drivers and equipment and public-private opportunities.
  -> Sentence earned (8.1 and 8.6): The measure is not simply ``add spaces'': it is a timed, communicated, operation-specific supply of safe
     rest/staging, with public and private sites both counted (FHWA 2015, p. 89).

## O. Next reads
CAAP 2017 (3 parts): interventions and implementation; Pulugurtha 2008 (2): land-use/conformity; Workbook 1970 (2): dispersion register;
Schulte & Venkatram part 2: street canyon. Small whole papers follow: Giuliano & O'Brien 2007, Monaco & Grobar 2004, Houston 2008,
Kuo 2018, Southerland 2023, Mohai & Lee 2026.
## O. Schulte, N., & Venkatram, A. (2018). *Urban Transportation and Air Pollution*. Elsevier.  [tag disp83; bib key schulte2018 -- already cited in the TeX at Ch.3-4, Ch.6]
Pages read this pass (extract part 1, pp. 17, 87, 89, 95, 97, 103, 104, 108, 112): the highway model, its near-road limits, barriers, and what AERMOD cannot do at street scale.

- p.87 -- RLINE represents each lane as a line source; vehicle wakes mix emissions over roughly vehicle height, so the model carries an initial
  vertical spread h0 (sigma_z,hwy^2 = h0^2 + sigma_z^2, eq. 4.8); without it the standard spread "may be unrealistically small" very close to the
  road and concentrations unrealistically large. Under low wind speed the wind meanders over large azimuths and produces concentrations at
  receptors UPWIND of the vector-mean direction; AERMOD and ADMS treat near-zero wind as a 360-degree horizontal spread.
  -> Sentence earned (8.3, kernel line): the near-road kernel is bounded below by the vehicle-height initial spread, so the 500 m range of the kernel
     is a property of h0 and sigma_w, not of the emission factor (Schulte & Venkatram 2018, p. 87).
  -> Sentence earned (8.4 / A1, sector predicate): below about 1.5 m/s the sector label is not a transport statement -- meander places the plume
     upwind of the hourly vector mean -- which is why calm hours are excluded from the port predicate and why the C6 signature is read at 1.5-3 m/s
     rather than at calm (p. 87).
- p.89 -- the highway model reproduces the Idaho Falls SF6 line-source tracer (54 m line, 1 m AGL) within a factor of two with very little bias;
  wind speed is evaluated at the mean plume height by iterating sigma_z = f(x, u*, L, U(z)) (eqs. 4.14-4.15).
  -> Sentence earned (8.3, Oath line): "within a factor of two" is the book's own accuracy claim for the kernel we use as an upper bound; our
     sigma_z^-1 half-range at 500 m (Table refit) is the same order (p. 89).
- p.95, p.97 -- solid barriers: the recirculation zone behind a barrier extends about six barrier heights (four when barriers stand on both sides);
  flow inside it runs back toward the upwind barrier at road level, so emissions inside the zone are modelled as a line source on the upwind barrier
  at half its height (eq. 4.24); the same leeward return flow is what street-canyon models (OSPM) encode.
  -> Sentence earned (8.6, remedy table, new row "roadside barrier"): a barrier of height H protects receptors beyond ~6H downwind and relocates,
     rather than removes, the near-road maximum; it is a measure for a fixed corridor (I-516, SR 21), not for a residential grid (pp. 95-97).
- p.103-104 -- a solid-plus-vegetation barrier (Sacramento, June 2016) lowered downwind UFP by 13% relative to a solid barrier, but vegetation also
  cut sigma_w by 25%, and lower turbulence can RAISE concentrations relative to no barrier when upwind turbulence is already low; >90% of model
  estimates within a factor of two, correlation poor. Simple summary model: sigma_z = h0 + sigma_w x / U, so sigma_z U is linear in x and the surface
  wind "needs to be measured" near the road.
  -> Sentence earned (8.3, the u, L indictment): the quantity the kernel needs is sigma_w / U at the road, which the one-minute KSAV record measures
     and the hourly record does not (our sigma_theta finding, 37% of lateral variance below the hour) -- the book's own closed form says why (p. 104).
  -> Sentence earned (8.6, same remedy row, caveat): vegetation added to a wall is not monotone in benefit; it helps when turbulence is already
     moderate and can hurt when it is low (pp. 103-104).
- p.112 -- AERMOD treats buildings only at neighbourhood/city scale through urban heat flux and boundary-layer height; PRIME downwash is for isolated
  point sources and "is not applicable" to roadway emissions at street scale; street-canyon models (OSPM, 10-100 m) are European operational practice.
  -> Sentence earned (8.3, scope line): Hudson Hill and Woodville are low-rise grids, not canyons, so the trapping regime of OSPM is not the one in
     play; the RLINE-form kernel with h0 is the right class, and its open inputs remain u and L (p. 112).

## P. Next reads
Schulte & Venkatram part 2 (pp. 117-141, street canyons, ventilation); Workbook 1970 parts 1-2 (stability classes, fumigation, line-source
nomograms -- the Turner tables behind our Turner A-G lookup); Pulugurtha 2008 parts 1-2 (conformity, MSAT, land use); CAAP 2017 parts 1-3.
## P. Turner, D. B. (1970). *Workbook of Atmospheric Dispersion Estimates*. US EPA AP-26.  [tag disp83b; bib key turner1970 -- already cited at Ch. 5 for fumigation]
Pages read this pass (extract part 1: pp. 13, 16, 36-37, 41-43). The sigma curves behind our Turner A-G lookup, their stated accuracy, and the
sampling-time and wind-rose rules that bear directly on an hourly, sector-conditioned contrast.

- p.13 -- the sigma_y, sigma_z curves "apply strictly only to open level country and probably underestimate the plume dispersion potential from
  low-level sources in built-up areas"; they represent a sampling time of about 10 minutes; under very light winds on a clear night "frequent
  shifts in wind direction usually occur which serve to spread the plume horizontally" and quantitative estimates are "nearly impossible".
  -> Sentence earned (8.3, kernel line; A1 calm rule): the Turner classes we condition on were drawn for open country and ten-minute samples, so a
     low-level urban source is dispersed more than the class says -- the direction of the bias is known, and it is the direction our within-class
     slope spread points (p. 13). The calm-hour exclusion has a 1970 pedigree: Turner refuses the estimate that Schulte & Venkatram (p. 87) say meanders.
- p.16 -- stated accuracy: where sigma_z is within a factor of two, concentrations "should be correct within a factor of 3, including errors in sigma_y
  and u"; the uncertainty in locating the mean wind over the averaging interval "can cause considerable uncertainty" at a specific point.
  -> Sentence earned (8.3, Oath line): factor-of-three is the Workbook's own bound on its receptor-point estimates; our kernel is used as an upper
     bound, not a predictor, which is the use the source itself licenses (p. 16).
- pp.36-37 -- effective height H rarely equals stack height; Holland's rise equation, 0.8-0.9 x dH under stable conditions; the maximum ground-level
  concentration from an elevated source occurs at an intermediate "critical" wind speed, not the lightest; aerodynamic downwash: the disturbed region
  around a building extends to at least twice its height and 5-10 heights downwind.
  -> Sentence earned (8.4.5, the IP Savannah stack): an elevated SO2 source reaches a 1.6 km receptor through a critical-wind-speed maximum, not a
     calm maximum, which is why the NNE exceedances at 1002 occur under the midday wind-speed class rather than at calm (pp. 36-37).
- pp.41-42 -- fumigation and plume trapping: the inversion-burn-off time of Pooler (1965), eq. 5.5; trapping under a stable layer at height L is
  approximated by letting sigma_z reach 0.47 L, then uniform mixing beyond 2 x_L; at the distance of maximum ground-level concentration the
  centreline concentration is greater by about a third.
  -> Sentence earned (8.4.5, the fumigation signature already cited): the Workbook's own formalisation of the morning maximum we attributed to the mill.
- pp.42-43 -- sampling time: concentrations fall with averaging time through meander, roughly as t^(-1/5) between 3 minutes and 2 hours (eq. 5.12,
  p = 0.17-0.2); seasonal averages from a stability wind rose assume the effluent is uniformly spread within a 22.5-degree sector (eqs. 5.13-5.14),
  "Note that a SSW wind effects a receptor to the NNE of a source."
  -> Sentence earned (A1 / eq. pred): the 30-degree sector predicate is the Workbook's wind-rose sector with a hourly average in place of a season;
     the one-fifth-power law says an hourly mean already sits ~20% below the ten-minute concentration the curves describe, a scale factor and not a
     sign change for the contrast (pp. 42-43).

## Q. Next reads
Workbook part 2 (line-source nomograms, problem 6); Schulte & Venkatram part 2 (street canyons); Pulugurtha 2008 parts 1-2; CAAP 2017 parts 1-3.
## Q. Pulugurtha, S., O'Loughlin, R., & Hallmark, S. (Eds.) (2008). *Transportation, Land Use, Planning, and Air Quality*. ASCE.  [tag plan82; bib key TBD -- not yet in companion_review.bib]
Pages read this pass (extract part 1: pp. 7, 11, 99, 202-207, 216, 250-251). A conference volume; the chapters that bear on 8.2 and 8.6 are
Claggett & Sun (FHWA, p. 99), Bai et al. (San Joaquin Valley, pp. 202-207), Morton et al. (Charlotte TRANUS, p. 216), Shackelford & Murray
(ATRI freight capacity, pp. 250-251), and the port chapter listed on p. 7 (Newman & Brown, Clean Air Act General Conformity for the Port of
Baltimore, p. 250 ff. -- part 2).
- p.11 -- the land-use/air-quality literature "has not established the underlying direction of causality -- whether neighborhood design
  influences travel behavior or whether preferences ... influence the choice of neighborhood"; EPA accepts land-use policy in SIPs on
  "limited empirical evidence".
  -> Sentence earned (8.6, decision rule): the identification problem of 8.1 (route share latent) is the freight twin of the self-selection
     problem this literature never solved for residents; the report's refusal to attribute until a route sample exists is the same discipline (p. 11).
- p.99 -- Claggett & Sun: conformity and NEPA hot-spot analyses multiply a MOBILE emission factor by VMT, and the outcome turns on the
  speed-estimation method; emission factors vary strongly with volume-to-capacity ratio.
  -> Sentence earned (8.3, emission layer): our e x X_{s,t} bridge is the hot-spot method's own form, and its weakest input in the regulatory
     literature -- speed at the link -- is exactly the term NPMRDS would supply and the counts do not (p. 99).
- pp.202-207 -- Bai et al.: an integrated UPLAN -> four-step travel demand -> gridded mobile-emissions chain; controlled growth lowers VMT 6.5%
  and VHT 12.5%, uncontrolled growth raises criteria-pollutant emissions 18-19% over controlled, at the regional scale, 2030.
  -> Sentence earned (8.2, scale caveat): regional land-use levers move inventories by tens of per cent over decades; a connector moves a
     corridor's share within a season -- the two are not on the same axis, and the report should not borrow the first's language for the second (p. 207).
- p.216 -- Morton et al.: TRANUS with random-utility location choice and a built-environment typology; emissions from portable emissions
  measurement systems (PEMS) coupled to assigned link volumes.
  -> Sentence earned (8.5.1, the unified model): the assignment-emission coupling we specified is the standard architecture of this literature;
     what is unusual here is the receptor layer and the identification status we state for the route share (p. 216).
- pp.250-251 -- Shackelford & Murray (ATRI): a freight capacity model that prices congestion to carriers and public agencies together;
  3.7 billion hours of delay and 2.3 billion gallons in 2003; road miles +6% against VMT +148% (1970-2003).
  -> Sentence earned (8.6, joint-gain): the carrier-side cost of congestion is the quantity ATRI already models for planners; the joint-gain
     frame of this report puts the residents' receptor on the same ledger-free footing -- one table, two losses (pp. 250-251).
APA for the bib: Pulugurtha, S. S., O'Loughlin, R., & Hallmark, S. L. (Eds.). (2008). Transportation, land use, planning, and air quality:
Selected papers of the 2007 Transportation Land Use, Planning, and Air Quality Conference. American Society of Civil Engineers.

## R. Next reads
Pulugurtha part 2 (Newman & Brown, Port of Baltimore General Conformity -- the one port chapter); Workbook part 2; Schulte-Venkatram part 2; CAAP 2017.

## R. Zimmerman, D. L., & Ver Hoef, J. M. (2024). *Spatial Linear Models for Environmental Data*. CRC.  [tag stat85a; bib key zimmerman2024]
Extract: text_lit/extracts/Spatial_Linear_Models_..._stat85a.part2.txt (pp. 157, 240, 243, 248, 252, 269, 359). Pages read this pass: 243, 248, 252, 269.
Tool note: p.399 (part3) is the book's index -- the back-matter filter missed it because its first line reads "Index spatial, 47", not a standalone "Index". Fix in hh_reading_extract v0.4.4: test the first token of the first line, not the whole line.
- p.243 -- OK weights "are affected by the spatial configuration of data sites and in particular by how spatially isolated a data site is from the others"; two clustered sites equidistant from the predictand each get less weight than a lone third site.
  -> Sentence earned (5, dependence): the four west-side receptors are a cluster and the LA monitor is isolated; any pooled estimate that treats them as five exchangeable draws over-weights the cluster, which is what the Driscoll-Kraay band already absorbs and what tab:geo should say in words (p. 243).
- p.248 -- when the nugget is measurement error, "the predictand of primary inferential interest should be ... a noiseless version of y0" (quoting Cressie 1991 p.128); the BLUP of the noiseless response is continuous and its error variance is not zero at data sites. Sill leaves the weights untouched and scales the variances; a larger nugget homogenises the weights, "resulting in more smoothing and less interpolation".
  -> Sentence earned (4 / A4): the PurpleAir correction and the FEM-receptor reconciliation are a nugget-as-measurement-error statement, so the quantity the paper predicts at a receptor is the noiseless concentration, and the within-sector contrast inherits a non-zero variance even at the sensor's own location (p. 248).
- p.252 -- the screening effect: a data site between another site and the predictand reduces the latter's weight; under a Gaussian covariance the screened weight can go negative; Stein (2002, 2011, 2015) gives the formal limit that justifies local-neighbourhood prediction.
  -> Sentence earned (8.3, kernel): the 500 m kernel's choice of exponential rather than Gaussian decay is not cosmetic -- under the Gaussian form a receptor screened by a nearer one would take negative weight, which has no physical reading for a line source (p. 252).
- p.269 -- the moss heavy-metals case: log Pb on (year 2001/2006, log distance-from-road, side-of-road); "the dominant effect was distance-from-road"; the 2006 fall is "possibly due to better coverings on trucks that transported ore on the haul road, although the P-value of 0.118 would be judged non-significant"; year-by-stratum differences are then tested by conditional simulation on the transformed scale and back-transformed.
  -> Sentence earned (8.1 / S4): the published twin of this design -- a haul road, log-distance decay, an up/down-wind side term and a before/after year -- declines to attribute a non-significant fall to a change in the trucks; the paper's refusal to attribute the PM decrement to the connector while the route share is unidentified is the same rule, applied at the same place in the model (p. 269).
  -> Method earned (7.5 / 8.5.1): conditional simulation of the whole surface on the transformed scale, then back-transformation, is how a per-polygon before/after difference should be reported when the response is logged -- the current log-scale check C3 reports a coefficient, not a surface (p. 269).

## S. Seinfeld, J. H., & Pandis, S. N. (1998/2006). *Atmospheric Chemistry and Physics*. Wiley.  [tag disp83c; bib key seinfeld2016 -- edition on the shelf to be confirmed against the title page]
Extract: text_lit/extracts/Atmospheric_Chemistry_and_Physics_..._disp83c.part2.txt (pp. 772, 875, 921, 956, 977, 989, 1244). Pages read this pass: 772, 875, 977, 989. p.921 is a reference list and p.1244 the index (same filter miss as above).
- p.772 (s.16.4.3-16.4.4) -- the similarity wind profiles hold "only [in] the lowest 10-15% of the planetary boundary layer, in which wind direction does not change significantly with height"; L "is not a parameter that is routinely measured"; Pasquill (1961)/Turner (1969) classes rest on 10 m wind, solar radiation and cloudiness.
  -> Sentence earned (8.3, stability paragraph): the 1333-class lookup is Turner's scheme and inherits its three inputs; the AERMET-lite ceiling and sky-cover fields in the KSAV hourlies are therefore the inputs the paper already holds, and the open item is L itself, not the class (p. 772).
- p.875 (s.18.8-18.9) -- statistical theory suits crosswind spread "regardless of the height but for vertical spread only in the early stages of travel from a source considerably elevated above the ground"; theory predicts "the ensemble mean concentration", and "any one realization" need not agree with it.
  -> Sentence earned (7.4 / C6): hour-by-hour scatter of a receptor about the kernel is the gap between one realization and the ensemble mean the kernel predicts, which is why the paper tests the kernel on window means and not on hours (p. 875).
  -> Sentence earned (8.3): the kernel's lateral spread may borrow the statistical form at any height; its vertical spread near a ground-level line source may not, which is the reason the RLINE-form initial spread of vehicle height (Schulte-Venkatram p. 87, note O) is carried rather than a sigma_z curve (p. 875).
- p.977 (s.20.4-20.5) -- in-cloud uptake of HNO3 has a characteristic time of ~5 s; "for less soluble gases like SO2, uptake is a complex function" of droplet distribution, H2O2 and pH.
- p.989 (s.20.6) -- daytime gas-phase SO2 oxidation "~1-5% per hour", in-cloud "~10% per minute for 1 ppb of H2O2"; representative SO2 dry deposition velocity 1 cm/s; "dry deposition of sulfur exceeds wet deposition in near-source regions".
  -> Sentence earned (8.4.4-8.4.5): at 1-5% per hour, a plume that travels 1.6 km to AQS 1002 in minutes arrives as SO2 essentially unconverted, so the 1002 record is a primary tracer of the stack and the sulfate the mill made was a regional product -- the near-field attribution rests on SO2 and should not borrow the PM2.5 decrement as corroboration (p. 989).

## T. Next reads
Zimmerman pp. 132 (spatial confounding) and 10 (sampling design) from part1; Seinfeld pp. 83, 227 (NOx, hourly standard) from part1; Stull met83d parts 1-3 (pp. 714-758 boundary layer and dispersion); Mensink 2021 pp. 127-128 (source apportionment, zero-out) and p. 310 (ship emissions).

## T. Zimmerman & Ver Hoef (2024), second pass -- the seeded comb's pages  [tag stat85b; bib key zimmerman2024]
Extract: text_lit/extracts/Spatial_Linear_Models_..._stat85b.part1.txt (pp. 32, 39, 55, 57, 79, 137, 155). Pages read: 55, 57, 79, 137, 155.
- p.137 (s.5.x, spatial confounding) -- restricted spatial regression and the Hughes-Haran (2013) variant "were put forward as methods for reducing
  the deleterious effects of spatial confounding, actually they yield inferior inferences and we strongly discourage using them. Instead, we recommend
  sticking with the GLS-based analysis of the original spatial linear model"; for the extremely concerned, "revert to an OLS-based analysis, or use the
  OLS estimator but properly account for spatial correlation in the estimation of its variance". Bias from confounding "only arises if the regression
  variables are regarded as random variables and are correlated with the spatial random effects" (Paciorek 2010); Lennon (2000)/Hanks et al. (2015):
  OLS coefficients on strongly autocorrelated regressors are overstated when residuals are also autocorrelated.
  -> Sentence earned (7 / 8.5.1): the paper's practice -- a site model with a sector regressor and Driscoll-Kraay / day-cluster errors -- is the second
     of the two courses the book endorses (OLS with a dependence-aware variance); the port-sector indicator is a fixed design variable, not a random
     regressor correlated with the residual field, so the confounding bias of Paciorek's scenario does not arise and the hazard is variance, which the
     DK band absorbs (p. 137).
  -> Sentence earned (8.3, kernel X_{s,t}): X is a strongly autocorrelated regressor (it inherits the wind's persistence), so its OLS slope e is the
     case Lennon names -- overstated when residuals are autocorrelated -- one more reason the bridge treats e as an upper bound (p. 137).
- p.55 / p.57 (Ex. 2.12) -- the residual decomposes as e(s) = Z(s) + delta(s), noiseless process plus measurement error; the covariance of e is
  C_Z(h) for h > 0 and C_Z(0) + sigma_0^2 at h = 0, and sigma_0^2 "satisfies the definition of the nugget effect".
  -> Sentence earned (4 / A4): the PurpleAir correction removes a common level shift, not delta(s); what remains at a receptor is the nugget, and the
     within-sector contrast at a single site carries sigma_0^2 twice (pp. 55, 57).
- p.79 (s.3.6) -- clean wet sulfate deposition: WLS nugget 0.086, partial sill 0.632 (kg/ha)^2, practical range 2,142 km; "at least three directions
  are needed to distinguish isotropy from geometric anisotropy, and four or more" for nongeometric; the rose diagram is "often ineffective".
  -> Sentence earned (5, space-time): with four west-side receptors in one cluster there are not three independent directions in the design, so
     anisotropy of the receptor field cannot be tested from the sensors and is taken from the wind instead -- the sector model is the anisotropy model (p. 79).
- p.155 (s.6.x) -- nugget as C(0) - lim_{r->0} C(r), from measurement error or microscale variation W_ms; every model in Table 6.2 but the cosine
  decays monotonically to zero ("Tobler's first law").
  -> Sentence earned (8.3): the exponential-with-nugget form is the one whose nugget term is a scalar multiple of the identity, which is exactly the
     structure the CR1/DK error already assumes at the receptor (p. 155).

## U. Stull (2015), *Practical Meteorology*, ch. 19 Pollutant Dispersion  [tag met83d; bib key stull1988 -> add stull2015 for this edition]
Extract: text_lit/extracts/Practical_Meteorology_..._met83d.part2.txt (pp. 735, 742, 749, 750, 751, 757). Pages read: 742, 749, 750, 751.
- p.742 -- mean wind "usually averaged over time (~30 min) or horizontal distance (~15 km)"; sigma_v > sigma_w reads as the "statically stable" case:
  "By looking at the spread of a smoke plume, you can estimate the static stability."
  -> Sentence earned (8.4.2 / Fig. sigma_theta): the one-minute KSAV record measures the lateral spread term directly, and the hourly record the mean;
     the 30-minute averaging convention is the reason the hour is the wrong unit for sigma_v and the right one for M (p. 742).
- p.749 -- plume rise: neutral z_CL = z_s + (a l_m x + b l_b x^2)^{1/3}, a = 8.3, b = 4.2 (19.16); stable equilibrium height
  z_CLeq = z_s + 2.6 (l_b M / N_BV^2)^{1/3} (19.19); worked example: a 75 m stack, 250 g/s SO2, rises 217 m to 292 m under 5 C/km stability.
  -> Sentence earned (8.4.4 / 8.4.5): a kraft-mill stack of the International Paper class sits in the stable-night equilibrium regime of (19.19) and the
     neutral-day rising regime of (19.16); the midday maximum at 1002 is the fumigation/unstable case, which is why the diurnal shape, not the
     absolute height, dates the source (p. 749).
- p.750 -- Gaussian footprint (19.20-19.21) is for PG classes C-F, "do not work for dispersion in statically unstable mixed layers"; sigma_v, sigma_w
  from the ABL chapter, sigma_y, sigma_z from Taylor's statistical theory; "faster wind speeds also cause more dilution".
  -> Sentence earned (8.3, stability paragraph): the RLINE-form kernel and the Gaussian footprint share the C-F domain; the A-B cells of tab:pgclass
     are outside both, and the convective procedure of p. 751 is the model for those hours (p. 750).
- p.751 -- convective mixed layers (PG A-B): looping plumes, dispersion "works completely differently than the small-eddy dispersion in neutral and
  stable ABLs", scaled by w* and z_i, mass-conserving crosswind-integrated concentration.
  -> Sentence earned (8.3): the kernel's sevenfold convective inflation found in v0.1 was a Gaussian form applied where the book says it does not
     apply; the Deardorff-scaled form is the correction the open u*, L inputs would allow (p. 751).

## V. Next reads
Mensink 2021 p. 244 (street canyon, disp83h part 2); Seinfeld pp. 772-774 whole (disp83g did not re-select them -- pull from the whole-text file
by page); Stull pp. 743-748 (Taylor's statistical theory, the sigma equations the kernel borrows); Zimmerman pp. 231-234 (haul road, second site).

## W. Mensink & Matthias (eds.) (2021), *Air Pollution Modeling and its Application XXVII* -- the seeded comb's pages  [tag disp83h; bib key to add: mensink2021 (mensink2022 exists for vol. XXVIII)]
Extract: text_lit/extracts/Air_Pollution_Modeling_..._disp83h.part2.txt (pp. 244, 285, 304, 310). Pages read: 244 (tail only), 285, 304, 310.
A proceedings volume: chapter authorship, not the editors', is what is cited. Each chapter's first page is its abstract.
- p.310 -- Toscano, Mele & Murena, "A CFD Model to Assess the Impact of Cruise Ship Emissions in the Port of Naples": "the presence of buildings very
  near to the docks can modify significantly the wind field and, as a consequence, the transport of pollutants emitted when ships are at berth.
  Models (Calpuff, SPRAY) normally adopted to assess the impact of ship emissions do not take in account this effect"; SO2 at berth ("hoteling
  phase"), CFD on a 7 km^2 x 1 km domain, "some differences" from CALPUFF.
  -> Sentence earned (8.2.2 / tab:vesselso2): the vessel-call test of 8.2.2 asked whether SO2 at 1002 rose with calls; the port-dispersion
     literature's own point is that berth emissions are shaped by the dock-side buildings the Gaussian models omit, so a null on calls at a
     receptor 2 km inland is a null on the regional term, not on the berth (p. 310).
- p.285 -- Leipzig multi-scale system (COSMO-MUSCAT -> urban CFD with buildings as permeability fields): "the observed values of NO2 and O3 are
  underestimated, in particular, at high traffic locations ... a likely reason is a still too coarse horizontal resolution".
  -> Sentence earned (8.4, the fused field): the Google field's failure to resolve the west-side cluster for PM2.5 (Fig. gaq_resolution) is the
     generic failure of a gridded model at traffic sites that this proceedings reports for a research-grade system too (p. 285).
- p.304 -- Cesari et al., bVOC from an idealised Quercus ilex park raises midday ozone in a Mediterranean city (ADMS-Urban nested in BOLCHEM).
  -> Sentence earned (tab:remedy, vegetation row): the vegetation caution already taken from Schulte-Venkatram pp. 103-104 has a second source --
     urban planting is not monotone in benefit for ozone either (p. 304).
- p.244 -- Haeger-Eugensson et al. (COWI/Gothenburg): CFD, OSM-type and Gaussian models run on the same input for four urban densities, validated
  on continuous measurements; only the tail of the page is in the extract, so the result is not recorded here.
  -> Next read: the whole page via the extractor with --question "street canyon;gaussian;cfd;validation" so the three-model comparison is in hand
     before 8.3 cites a canyon result.

## X. What the lift run (v0.4, 23:34 CDT) settled about the method
Seinfeld: lift >= 1.5 beyond the seeds = atmospheric diffusion (2.64), deposition (1.99), steady state (1.60) -- the dispersion chapter's own
vocabulary and nothing from the aerosol chapters; pages 772-774, 875-889 are where the seeds live. Mensink: street canyons, particulate matter.
Zimmerman: nothing beyond the seeds clears 1.5 (partial sill 1.39), i.e. the seeds already name the neighbourhood. Stull: no lift above 1.08 --
the chapter-19 vocabulary (sigma_y, sigma_z, Taylor, Lagrangian time scale, footprint) is not in the global top-40 stems/bigrams, so the graph has
no node to lift. That is the next tool step (v0.5): add the top bigrams of the seeds' own pages to the candidate set before building the graph,
so a chapter's local vocabulary can be lifted even when the book's global tables do not carry it.

## Y. Corrections to W, and the Gothenburg chapter located  [tag disp83l; bib key mensink2021 -- added in v7.100i]
- The Leipzig system of p.285 is B. Heinold, M. Weger, O. Knoth, R. Schroedner, T. Mueller and L. Toenisson (TROPOS), chapter DOI
  10.1007/978-3-662-63760-9_39 -- "High-Resolution Air-Quality Modeling in Urban Areas"; W cited it by city only. The sentence stands.
- The three-model canyon comparison (CFD, OSPM-type and Gaussian on one input, four urban densities, continuous validation) is
  M. Haeger-Eugensson, C. Achberger, H. Nygren, E. Baeck, A. Bjurbaeck, M. R. Garcia (COWI/Gothenburg) and J. Forssen (Chalmers),
  DOI _37; its body is on pp. 271-273 of disp83l part 1, not yet read -- next read.
- Duchene et al. (RMI), DOI _47, climate-model uncertainty to urban impact: not relevant to Section 8; recorded so the page is not re-pulled.
- Seinfeld disp83m: the bigram-only question dropped every reference list and index page (206 back-matter pages now excluded, 143 before) but still
  chose chapter 10/17 aerosol pages for `mixing ratio` and `point source`; p.915 is the one new dispersion page (plume rise, point source).
  772 and 875 were not re-selected because MMR diversity treats them as near-duplicates of 915 under this term set. Reading of 772/875 is already
  in S; 915 is next.

## Z. Mensink & Matthias (2021), part 1 of the lift comb -- read 23:57 CDT  [tag disp83l; bib key mensink2021]
- pp.271-273 -- Haeger-Eugensson et al. (COWI/Chalmers), "Air Quality Modeling in Dense Urban Areas at Ground Level -- CFD, OSM or Gauss?":
  NO2 in street canyons "can become 5-times higher, compared to open conditions"; "Gaussian models cannot simulate dispersion at ground level in
  dense urban settlements"; two Gauss models (ADMS, Dispersion-Road), OSPM-type (SIMAIR) and CFD (Miskam) on the same input at four Swedish sites;
  CFD best at every site, OSM under by 48% in Gothenburg (no canyon-to-canyon export), and "for the open road case, Lerum, the difference between
  the CFD and Gauss modeling is very small".
  -> Sentence earned (8.3, kernel domain): the west-side grid is one- and two-storey on wide lots -- the Lerum case, not the Gothenburg one -- so the
     RLINE-form kernel's Gaussian lineage costs little here, and the canyon factor of five is the error the paper would make only if it moved the
     method to a downtown receptor (pp. 271-273). Pairs with Schulte-Venkatram p.112 (note O): the two independent sources agree.
- p.127 -- Theobald et al. (CIEMAT), zero-out source apportionment: Thunis et al. (2019) name four properties a method should have, "unambiguity,
  additivity, linearity and dynamicity"; brute-force/zero-out "can lack linearity and additivity when applied to secondary pollutants", errors
  smaller for reductions below 50%, "the results are only valid for the range of emission reductions applied".
  -> Sentence earned (8.5.1 / tab:attrib): the paper's three-term decomposition of delta_s (counted volume, emission factor, external source) is a
     brute-force apportionment in Thunis's sense; it is additive for primary PM2.5 and SO2 and would not be for the ozone or secondary-sulfate terms,
     which is why the SO2 attribution of 8.4.5 is the one the method can carry (p. 127).
- p.63 -- Matthias et al. (Hereon/DLR), traffic emissions 2040 for Germany: multi-model chain with "fleet composition models and an up-to-date set
  of emission factors"; NOx from traffic -75-80% by 2040 across all three scenarios; traffic's share of NO2 halved.
  -> Sentence earned (8.5.1, the e term): fleet turnover alone moves the emission factor by a factor the connector cannot, over a decade; a per-window
     e is unidentified here (bridge panel) and would in any case be confounded with turnover at the scale this chapter reports (p. 63).
- p.244 -- Karl & Ramacher, EPISODE-CityChem: a 3-D Eulerian grid "with sub-grid Gaussian dispersion models, allowing computation of pollutant
  concentrations near road traffic and industrial point sources", 1 km main grid, 100 m receptor grid, line sources and point sources with sector
  temporal profiles.
  -> Sentence earned (8.5.1, architecture): the unified model's line-source kernel inside a regional term is the standard urban-CTM architecture;
     the paper's receptor grid is four sensors rather than 300 x 300 cells, and that is the identification gap, not the model form (p. 244).
- p.265 -- Armand & Duchenne, PMSS validation (Michelstadt wind tunnel, CUTE): "the main part of the numerical results is in a factor of two";
  worse in canyons and courtyards than in the open square.
  -> Sentence earned (8.3, accuracy claim): factor-of-two is the accuracy the dispersion community claims for itself in open geometry -- the same
     figure Schulte-Venkatram p.89 gives for RLINE -- so the kernel's within-class misfit of forty-fold is not a model-family number (p. 265).

## AA. Seinfeld & Pandis, disp83m part 2 -- read 00:37 CDT  [bib key seinfeld2016]
- p.990 (s.20.6.3-20.7, Hales 1991 synthesis) -- "SO2 is emitted primarily from point sources"; "SO2 is not scavenged efficiently from fresh
  plumes, but this efficiency improves as the plumes age and dilute"; "roughly one-third of the sulfur emitted annually in North America is
  believed to be removed by precipitation"; NO2 -> HNO3 by OH "is approximately 10 times faster than the OH reaction with SO2", peak daytime
  conversion "~10-50% per hour"; the N2O5 pathway "will operate only in the nighttime, as during the daytime NO3 photolyzes rapidly";
  "virtually no NOx is removed from fresh plumes".
  -> Sentence earned (8.4.4-8.4.5, with p.989): a fresh SO2 plume is neither converted nor scavenged over the 1.6 km to 1002, which is the
     chemistry behind reading the analyser as a primary tracer of the stack (p. 990).
  -> Sentence earned (S1, S10, S12 -- the NO2 statements): at 10-50% per hour, a daytime NO2 excess that is corridor-wide (S10, 25 km) is
     being renewed continuously along the corridor, not transported from the gate; at night the loss pathway changes to N2O5 and NO2 persists,
     so the night residual of Fig. 17 and the port-sector NO2 contrast of S1 are the same hours seen by two instruments (p. 990).
- p.915 -- end-of-chapter exercise (elevated point source, classes F/D/B, power-law K); no sentence. p.795 (Koehler curves) and p.688 (SOA
  yields, "uncertain by a factor of >2 for significantly different scenarios") are outside the paper's chemistry; the factor-of-two line is noted
  as the aerosol community's own accuracy claim beside Schulte-Venkatram p.89 and Armand-Duchenne (note Z).
- Comb note: with the bigram-only question, the Seinfeld extractor still spent 9 of 14 pages on aerosol chapters because "mixing ratio" and
  "point source" are frequent there; for this book the dispersion chapter is best pulled by page range (pp. 762-790, 865-900) once, not by terms.

## AB. Giuliano and O'Brien (2007): appointments are not total service time
Read this turn: text_lit/repo/literature/2007 Reducing port-related truck emissions The terminal gate appointment system at the Ports of Los Angeles and Long Beach.txt, extraction pages 1-8 (printed pp. 460-467). The connector returned a truncated text after page 8; later pages are not claimed read. Existing TeX key: giuliano2007.

Page 4: AB 2650 regulated waiting to enter terminal property, not all waiting inside the terminal; it had no jurisdiction over internal queues. The authors distinguish a full before/after evaluation from the mixed evidence their limited data permitted.
Page 5: no terminal made special arrangements for appointment trucks once inside. Page 7: the trucking company selected subscriptions and made appointments for its contract drivers; mean appointment adherence was 63%, with marine-terminal delays the most common reason given for missed appointments. These are Southern California study observations, not Savannah estimates.
Page 8: turn time includes both gate entry and completion inside the terminal; respondents did not report unequivocal improvement.

Analytical implication: route offers, road passage speeds, gate entry and internal service time are distinct observations. Even jointly they do not reveal who pays for waiting or who controls the driver's schedule. In the three-party loss model, the carrier and driver must have separate time/payment terms; appointments cannot be assigned a guaranteed positive sign for either merely because they exist.

## AC. Evidence corrections pending in the text
The night-grid measured quantity is hourly ALL-VEHICLE volume share. Heavy-night counts allocate daily F8-F13 using that share. Passage does not establish parking, staging, a closed gate, unpaid work, or causation by the connector. Intervals covering zero do not reject every negative alternative or prove equivalence.
The plot's current panel b averages directional interval endpoints; that is not a joint/bootstrap interval for pooled traffic. Keep directional CSV intervals as the inferential evidence until panel b is recomputed from combined daily observations.
The speed table contains all-vehicle daily speed statistics unless the producing script establishes a class-specific selection. Those speeds are not truck journey durations, route speeds, stopped-time measures or observations of waiting.
ORS car vs HGV offers can differ. Identical reported lengths do not establish identical geometry; street-name zero means no matching instruction label, not verified physical absence.

## AF. Stull, Practical Meteorology (2015) -- what the met83g comb returned, pp. 433, 665, 675 (read 2026-10-14 from text_lit/extracts/..met83g.part1.txt)
Method note first. The met83g run was `--auto` plus `--question`, and the book's own top stems (find, check units, sample application,
answer given -- the worked-example pedagogy, which the df cap removes from the graph but not from the extractor's --auto terms) out-voted
the five question terms: 14 pages, none in the stable-boundary-layer chapter (pp. 191-200) the graph pointed at. Pages 125, 507, 549,
641 are moisture flux, bow echoes, thunderstorms and tropical cyclones and earn nothing. Rule for the next comb: a *targeted* comb
(question terms chosen from the graph) runs with `--question` only; `--auto` is for the first, exploratory pass. met83g2 below does that.
What the three usable pages earn:
- p. 433 (eqs 12.13-12.15): "At night, convective turbulence ceases, a stable boundary layer develops"; mixed-layer depth grows as
  z_i = (2 Q_Ak / gamma)^{1/2}, the square root of accumulated daytime heating over the morning lapse gamma = dtheta/dz. -> 8.4.2 / tab:pgclass:
  the E-G night cells are the regime in which the near-surface source is trapped, and the morning transition out of it is a sqrt-in-time
  process, so the 06:00-09:00 hours are not one stability class; one sentence beside the gate-hours shading of Fig. 17.
- p. 665 (eq. 17.4): steady thermal updraft W = [ g z_i (theta_vp - theta_ve) / (C_w T_ve) ]^{1/2}, C_w ~ 5; "warmer thermals in deeper boundary
  layers have greater updraft speeds". -> 8.3 stability paragraph: the convective (A-B) cells that tab:pgclass sets aside have W of 3-4 m/s for a
  1 km layer, larger than the horizontal U that gates the port predicate, which is the physical reason those cells lie outside the kernel's domain.
- p. 675 (eqs 17.18-17.20): Froude number for a stable layer, Fr_2 = M / [ (g/T_v)(dtheta_v/dz) ]^{1/2} h, subcritical for Fr < 1 (upstream flow
  "feels" a downstream obstacle), supercritical for Fr > 1. -> Terrain panel (tab:terrainpop): whether the 5-6 m terrace under the three west-side
  receptors is felt by stable-night flow is a Froude question in h = 5-6 m and the surface-layer dtheta_v/dz, not a slope question; with the
  KSAV inputs alone Fr_2 is not computable (no dtheta_v/dz), which is one more item the AERMET-grade inputs of tab:pending supply. The "no drainage
  term" decision stands; its stated ground becomes Fr, not the aspect.
Edition on the shelf: 2015 (bib key stull2015, added v7.100i). Pages are the PDF's own folios as printed in the running head.

## AD. Zimmerman & Ver Hoef (2024), the Cape Krusenstern haul-road case end to end -- pp. 25-26, 118, 235, 269 (read 2026-10-14 from text_lit/extracts/..stat85d2.part1.txt; the targeted --question-only comb)
The published twin of our design, now read as a whole rather than at its conclusion (p. 269, note R).
- p. 25-26 (Example 1.4): design. Red Dog mine haul road across the park to the coast; "it is theorized that dust escapes into the environment from
  trucks"; mosses as biomonitors because they take nutrients from the air; sampled 2001 (Hasselbach et al. 2005) and 2006 (Neitlich et al. 2017),
  sampling densest near the road (Fig. 1.8A), five prediction strata with the highest density in stratum 1 at the road (Fig. 1.8B). Explanatory
  variables: log distance from road, side of road (N/S), year, elevation, slope, aspect. The third question posed is ours verbatim in another
  domain: after the 2001 analysis trucks switched from tarps to hydraulic covers -- "did the use of hydraulic covers reduce environmental
  contamination?" -> 8.1 and 8.5.1: the intervention (a change in how the trucks run, not how many) sits between two sampling years exactly as
  the connector sits between ctrl25 and post26, and the receptor layout (dense near the road, sparse far) is the one tab:geo describes.
- p. 118 (OLS, model 4.11): four intercepts, two slopes -- 7.426 (2001 N), 6.744 (2006 N), 7.242 (2001 S), 6.560 (2006 S); slopes -0.515 (N),
  -0.602 (S) in log Pb per log metre; R^2 = 0.89 from the explanatory variables alone; residual semivariogram sill falls ten-fold (2.0 -> 0.2) yet
  still shows dependence, strongest parallel to the road (the 45 degree direction). -> 8.3 and A3: the road-distance term explains most of the field
  and the residual dependence is anisotropic along the source line -- the wind-sector regressions should expect the same (residual correlation
  along the I-516 / SR 21 axis, not isotropic), which is the anisotropy the four clustered receptors cannot test (note T, p. 79).
- p. 235 (REML-EGLS, Sec. 8.8.4): exponential covariance, range 86.9, partial sill 121.2, nugget 0.215 -- "far beyond the bounds" of the data,
  the likelihood ridge between partial sill and range (Figs 8.5, 8.12C); the 2006 fitted lines behave like the toy example in which the GLS mean
  exceeded almost all observations. -> 8.5.1 and C10: a weakly identified range/sill pair is the published face of our prior-dependent pooled
  posterior; the authors keep the model as "perfectly capable and reasonable" once the ridge is understood -- the same posture as reporting the
  dichotomy rather than a point (M4).
- p. 269 (conditional simulation, Sec. 9.12.3): dominant effect distance from road; the 2006 lowering "possibly due to better coverings on
  trucks" at P = 0.118 "would be judged non-significant"; inference back on the original scale by simulating equiprobable surfaces per stratum
  and computing the 2001-2006 difference on each. -> 8.5.1: the stratum-wise simulated contrast is the form a polygon-level post26-ctrl25
  statement should take once the perimeter streets fix the polygons -- the difference is computed on simulated surfaces, not read off a coefficient.
Sentences earned (one each, for the next TeX patch): 8.1 beside S4 -- the twin's intervention is a change in vehicle practice between two
sampling years, tested as a year effect with the road-distance slope held, and left unattributed at P = 0.118; 8.3 -- residual dependence after
the distance term is anisotropic along the road, so the kernel's residual should be modelled along the corridor axis; 8.5.1 -- polygon contrasts
are to be computed on conditionally simulated surfaces per stratum, which is the form the perimeter-street request makes possible.

## AE. Seinfeld & Pandis (2006, 2nd ed.), ch. 19 Dry Deposition, pp. 923-937 (read 2026-10-14 from text_lit/extracts/..disp83n2.part1.txt; targeted --question-only comb, 14 of 14 pages in the chapter)
- p. 923-924 (19.1): F = -v_g C at a reference height (10 m or less); v_g bundles three steps in series -- aerodynamic transport through the surface
  layer, Brownian/molecular transport across the quasi-laminar sublayer, uptake -- and "all the complexities ... are bundled in a single parameter",
  entering models as a surface boundary condition on the diffusion equation. -> 8.3: the RLINE kernel has no sink; a receptor-fence term is one
  parameter, v_g, at the receptor height, and the kernel's dose-response slope absorbs it -- a reason the implied factor reads as a bound.
- p. 925-926 (19.2, eqs 19.2, 19.7): v_g^{-1} = r_a + r_b + r_c for gases; for particles r_c = 0 and settling runs in parallel,
  v_d = (r_a + r_b + r_a r_b v_s)^{-1} + v_s. r_a + r_b falls with wind speed and vegetation height and is smaller under unstable than under stable
  or neutral conditions; typical r_a at 4 m/s: grass 60, crop 20, conifer 10 s/m. -> 8.3 stability paragraph: deposition is weakest exactly in the
  E-G cells where tab:pgclass puts the largest increment -- the night increment is partly the sink switching off, not only the source trapping;
  the two are not separable from a receptor series alone.
- p. 928-929 (Fig. 19.2, 19.3): v_d has its minimum for 0.1-1.0 um particles (Brownian too weak, impaction not yet effective); 2-20 um go by
  impaction, >20 um by settling; "uncertainties in ambient particle size distributions thus have a marked effect" on v_d; at night stable
  stratification "effectively diminish[es] the overall dry deposition flux". -> 8.4 and A4: PM2.5 sits in the deposition minimum, so the fence sink
  is small for the accumulation mode the PurpleAir reads and larger for the coarse fraction the T640 also reports -- a reason the FEM/sensor
  reconciliation need not be one number across sizes.
- p. 929 (19.3): r_a from flux-gradient similarity, K proportional to u_* z modified by phi(z/L); L the Monin-Obukhov length. -> the same unmeasured
  input (L) that note S names for the kernel also governs the sink; AERMET-grade inputs fix both at once.
- p. 932 (eq. 19.19, Zhang et al. 2001): r_b^{-1} = eps_0 u_* R_1 (E_B + E_IM + E_IN), collection by Brownian diffusion (Sc^{-gamma}, gamma 1/2..2/3
  by land use), impaction, interception; R_1 the sticking fraction. -> tab:remedy vegetation row: the barrier/vegetation benefit of Schulte-Venkatram
  pp. 103-104 (note O) is this E_IM + E_IN term made large by leaf area; it is a deposition gain, not a dispersion gain.
- p. 935-937 (19.5): canopy resistance r_c dominates SO2 deposition to plants (Matt et al. 1987); stomatal r_s 30-300 s/m by day, higher at night;
  cuticle resistance falls with humidity. -> 8.4.5: SO2 at 1002 has a diurnal sink as well as a diurnal source; the midday NNE exceedances are
  read against a smaller daytime r_c, i.e. the record under-states the midday plume relative to night by the stomatal cycle.
Sentences earned: 8.3 (one) -- the kernel carries no sink, and the sink it omits is smallest where the increment is largest (stable nights, 0.1-1 um),
so the stability-class increment is a joint signature of trapping and of a switched-off sink; 8.4.5 (one) -- the SO2 series is read against a
daytime canopy sink of 30-300 s/m that closes at night, so day/night contrasts at 1002 are not source contrasts alone; tab:remedy (one row) --
vegetation barriers act through E_IM + E_IN, a deposition gain. Edition on the shelf 2006 (bib key seinfeld2016 per v7.100h; check the year
in the bibitem before citing ch. 19 by page).

## AF-2. Stull (2015) -- the pages the targeted comb (met83g2, --question only) put in front of us: pp. 154, 191, 193, 412-413, 508 (read 2026-10-14)
The --question-only run selected the stable-layer and drainage pages the --auto run never reached; the rule in AF stands.
- p. 154 (ch. 5): static vs dynamic stability; nonlocal turbulence -- "a thin region that is locally stable might become turbulent if an air parcel
  moves through it from some distant source", so stability is read on the whole sounding, not at one level. -> 8.3 stability paragraph and the
  Turner-class lookup: a 10 m class is a local reading; the kernel's z-scale under E-G assumes no nonlocal mixing, which the twice-daily Charleston
  soundings of tab:pending would test.
- p. 191 (eq. 6.10-6.11): stable-boundary-layer growth at night with the flat-ground caveat stated as "a poor assumption"; onset and depth laws in
  the residual-layer temperature T_RL, wind M and surface heat flux F_H -- "faster winds and drier air delay" the onset. -> 8.4.2: the night cells
  are a function of (M, F_H, T_RL - T_d), i.e. the stable-night indicator of the terrain panel (sun down, u < 2 m/s, Turner E-G) is the first two of
  these and the KSAV dew point is the third, available now.
- p. 193: "even gentle slopes can cause katabatic drainage of cold air into the valleys and depressions", which are then the favoured locations
  for fog; the idealised equations "should not be used for operational forecasting". -> terrain panel: the 5-6 m terrace is a gentle slope in this
  sense; the no-drainage decision rests on the downslope cells reading nothing (note AF, Fr), not on the slope being too small to matter.
- p. 412-413 (eqs 12.1-12.2): slope force per mass F/m = (g/T_e) Delta-theta (Delta z/Delta x); worked case 0.072 m s^-2 at 20 K over 0.1 slope,
  "two orders of magnitude greater than the typical synoptic forces"; Coriolis enters only on multi-day drainage. -> for our terrace, Delta z/Delta x
  of order 5 m over 500 m = 0.01 and Delta-theta of a few K gives F/m of order 10^-3 m s^-2 -- small but not negligible against a 1 m/s calm-hour
  wind; the quantity is computable from KSAV temperature and the 10 m DEM already in met/site_terrain_10m.csv. New computation proposed below.
- p. 508: between midnight and sunrise static stability of the boundary layer increases and "cold nocturnal boundary-layer air resists rising";
  the residual layer above holds the previous day's mixed-layer air. -> 8.4.2 and Fig. 17: the after-hours heavy traffic sits under exactly this
  layer; the night increment of tab:pgclass is read in it.
Sentence earned (one, 8.4.2 or the terrain panel): the stable-night cells are the regime of eqs 6.10-6.11, whose inputs -- residual-layer wind,
surface heat flux and dew-point depression -- are KSAV quantities, so the night increment can be conditioned on them now rather than on the
Turner class alone.
Data/analysis the reading invites (answering TL's question: yes, readings may open new grabs or analyses, and these three are cheap):
1. Slope-force proxy at the receptors: F/m = (g/T) * Delta-theta * s from KSAV hourly T, the KSAV-minus-1002 on-site temperature difference where
   1002 reports one, and s from site_terrain_10m.csv; hours with F/m > 10^-3 m s^-2 and u < 1.5 m/s flagged as drainage-capable. Script hh_drainage_force.py;
   inputs on disk. Status it can change: none in tab:adm; it sharpens the terrain panel's ground from "cells read nothing" to "cells read nothing
   and the force is this small".
2. Night-cell conditioning: re-cut tab:pgclass E-G rows by dew-point depression tercile (T - T_d from KSAV) -- the T_RL - T_d term of eq. 6.10 --
   to see whether the night increment lives in the dry-clear nights (radiative stable layer) or all nights. hh_increment_by_stability.py takes one
   more column; inputs on disk.
3. Charleston soundings (met/kchs_soundings_v1.csv is already on disk, 3 MB): the 00Z sounding's inversion depth per night as the z_i for the night
   cells, replacing the Turner class by a measured depth -- the nonlocal-stability point of p. 154. hh_mixing_height.py already parses KCHS.

## AG. Mensink & Matthias (eds.) 2021, Air Pollution Modeling and its Application XXVII -- the disp83o comb's pp. 283-285 (Heinold et al., Leipzig), 289 (Tinarelli & Trini Castelli, UDINEE), 310 (Toscano, Mele & Murena, Naples) (read 2026-10-14)
A proceedings volume: each page is a chapter head, so what it yields is the state of practice, not derivations. Three chapters bear on us.
- Toscano, Mele & Murena, ch. 44 (p. 310): cruise-ship hoteling emissions in the Port of Naples; the models "normally adopted to assess the
  impact of ship emissions" are Gaussian (CALPUFF, AERMOD) or Lagrangian (SPRAY) and "do not take in account" buildings near the docks, which
  modify the wind field at berth; a CFD domain of ~7 km^2 x 1 km with 10^7 cells, SAS hybrid turbulence, SO2 on seafront facades, differs from
  CALPUFF. -> 8.2.2 and 8.4.5: the at-berth SO2 plume is the quantity our vessel-dose table reads against, and the state of practice says a Gaussian
  model of it near buildings is the weaker tool; our finding that the 1002 SO2 record is the mill's, not the berths', rests on bearing and dating,
  not on a dispersion model, which is the right ground given this chapter.
- Heinold et al., ch. 39 (pp. 283-285): COSMO-MUSCAT at neighbourhood scale with a CFD downscaling in which "obstacles are represented by
  permeability fields", so resolution can be coarser than building-resolving; evaluated against four stationary sites and mobile campaigns in
  Leipzig; PM10 and NO2 matched at urban background, NO2 and O3 "underestimated, in particular, at high traffic locations", attributed to
  horizontal resolution. -> 8.3 and 8.6.1: near-road underestimation at the model's finest scale is the published norm; the kernel's misfit at the
  receptors is in the same direction and for the same stated reason (resolution of the surface layer), and a permeability-field treatment of the
  low-rise grid is the available step between RLINE and a street-canyon model, should one ever be needed (note O said the grids are not canyons).
- Tinarelli & Trini Castelli, ch. 40 (p. 289): MicroSpray on JU2003 puff releases, Oklahoma City; "mostly, only single values of wind speed and
  direction are available ... observations are inevitably affected by local effects and might not be fully representative of the actual incoming
  flow"; two wind inputs per case, the output difference is the uncertainty. -> 8.3 and the sigma-theta figure: our one-minute-vs-hourly result and
  the on-site-vs-KSAV 30 degree agreement are this chapter's sensitivity made quantitative for one site; the honest practice is two wind inputs per
  hour (KSAV and the 1002 anemometer) with the spread carried, which hh_wind_audit.py already measures and tab:model could carry as a band.
Sentences earned (one each): 8.2.2 -- the at-berth plume is the case the state of practice says Gaussian tools handle worst near buildings, so the
SO2 attribution is made on bearing and date and not on a modelled plume; 8.3 -- near-road underestimation at the finest model scale is the
published norm (Leipzig), the same direction as the kernel's misfit here; 8.3 -- the two-wind-input practice of UDINEE is what the KSAV/1002
pair makes possible and tab:model should carry as a band. Status change: none in tab:adm.

## AH. Zimmerman & Ver Hoef (2024), pp. 131-139, 155, 248, 304, 352 -- the stat85d comb's second part (read 2026-10-14)
Pages 137, 155 and 248 were taken in notes T and R; what is new here is pp. 131-132 (the definition of spatial confounding), p. 304 (process
mean vs realised mean) and p. 352 (cross-semivariograms), and one line on p. 137 not previously recorded.
- pp. 131-132 (Sec. 5.5, "spatial confounding and the red shift"): spatial confounding is "approximate collinearity of the regression variables
  corresponding to the model's fixed effects with variables corresponding to implicit random effects that yield the model's covariance
  structure" -- distinct from ordinary collinearity; it inflates the variance of the GLS estimator. -> 8.5.1: the port-sector indicator times post
  is a fixed effect whose spatial pattern (one bearing from every receptor) is the pattern the regional random effect also carries; the hazard
  named in note T (variance, not bias) is this definition applied.
- p. 137 (one line not in T): bias from confounding "only arises if the regression variables are regarded as random variables and are correlated
  with the spatial random effects"; Paciorek's additional bias needs a regressor decomposable into a confounded and an unconfounded component. ->
  the kernel dose X_{s,t} is such a random regressor (it inherits the wind), and the second clause is the case for us: X splits into the sector
  component (confounded with the regional field) and the within-sector speed/stability component (not) -- which is why the within-class slopes of
  tab:bridge are the part of the bridge that can be read, and the sector main effect is not.
- p. 304 (Sec. 11.3-11.4): under positive correlation the variance of a sample mean exceeds sigma^2/n but the variance of a *difference* is
  2 - 2 rho and goes to zero as rho -> 1: "strong correlation among the errors ... better reveals any differences due to the treatment effects";
  the estimand must be stated as a treatment effect added to the realised mean (mu_r + tau_i = mu + tau_i + e-bar), in which case inference is
  prediction, not estimation. -> 2 Estimand and 7: the within-sector DiD is a difference of correlated means at the same site, so its precision
  benefits from the very dependence that widens the level's interval; and delta_s is, in this vocabulary, an effect on the realised mean of the
  2025-2026 record, which is the BLUP framing -- one sentence for the Estimand section's remark.
- p. 352 (Sec. 12.3): sample cross-covariance and variance-based cross-semivariogram between two variables; comparing C_lm(h) with C_ml(h)
  tests symmetry; standardise by sample sd when the variables are not commensurate. -> 5 Space-Time: the receptor-pair statistics of tab:sep
  are the univariate case; the PM2.5-NO2 (sensor-TEMPO) pair at the same sites is the bivariate case the book's tools cover, and the symmetry
  comparison is a test of whether the port signal leads in one variable -- an analysis not yet run, inputs on disk (hh_hourly_v2.csv, the TEMPO
  receptor cells).
Sentences earned: 8.5.1 (one) -- the hazard is spatial confounding in the book's sense, a fixed effect collinear with the implicit random effect,
and its consequence here is variance, with bias arising only through the sector component of the random regressor X; 2 Estimand remark (one) --
delta_s is an effect on the realised mean of the record and its within-site difference gains precision from the dependence that widens the
level. Analysis invited: cross-semivariogram of PM2.5 and NO2 at og/hh/wv with the symmetry comparison (new script, inputs on disk).

## AG-2. Mensink & Matthias (eds.) 2021 -- the disp83o comb's first part, pp. 30, 63, 75-78, 115, 127, 190, 248, 271 (read 2026-10-14)
Chapter heads again; what each lends is a stated method or a stated number, not a derivation. Note Z already took Theobald (zero-out properties),
Matthias (2040 fleet) and Haeger-Eugensson (canyon vs open road) at the level of their claims; the pages here add the clauses those claims rest on.
- Theobald et al., ch. 16 (p. 127): the four properties a source-apportionment method must be judged on, after Thunis et al. 2019 -- unambiguity,
  additivity, linearity, dynamicity; brute-force (emission-reduction) methods lose linearity and additivity for secondary pollutants, with errors
  reduced only by small (< 50%) reductions and results then valid only for that range. -> 8.5 and tab:attrib: the two-source split
  (hh_source_split.py) is a brute-force apportionment of a mostly primary PM2.5 increment, so linearity is the property to claim and additivity the
  one to check; the claim should be written as valid for the reduction range actually observed (the 2025-26 Brampton deficit), not as a general
  attribution -- one sentence for the 8.5 Oath line.
- Matthias et al., ch. 6 (p. 63): a model chain -- transport demand -> fleet composition -> emission factors (HBEFA-class) -> CMAQ -- with NOx
  falling 75-80% by 2040 across all three scenarios and traffic's share of NO2 halved. -> 8.6 measures table: the clean-truck row's evidence base is
  of this kind (fleet turnover, not routing); the quantity the gate records would supply is the fleet-age distribution the chain needs.
- Frid, Haeger-Eugensson & Rayner, ch. 8 (pp. 75-78): HBEFA emission factors for 2016 and 2030 by vehicle class; the NO2 improvement to 2030 is
  "most likely ... caused by a shift towards Euro VI for heavy transport"; a single high-concentration hour used to map the scenario ratio, with up
  to 35% further reduction "at the most heavy trafficked road sections". -> 8.4 / tab:no2: the NO2 excess under port flow is the pollutant on which
  fleet turnover acts fastest; a hour-of-record ratio map is a form our TEMPO cells could take once a second year of scans exists.
- Aksoyoglu et al., ch. 14 (p. 115): same CAMx version, same year, two projects -- differences came from boundary conditions, biogenic emissions
  and the vertical distribution of anthropogenic emissions, not from meteorology. -> A3 and the regional term: what moves a regional model's PM2.5
  is its boundary and its biogenic inputs, which is the content of our regional factor xi; the ty covariate is the empirical stand-in for exactly
  those two inputs.
- Haeger-Eugensson et al., ch. 37 (p. 271): NO2 in street canyons "can become 5-times higher, compared to open conditions"; Gaussian models
  "cannot simulate dispersion at ground level in dense urban settlements"; CFD or obstacle-resolving (OSM) models needed there; four environments
  from dense to open suburban validated on continuous measurements. -> 8.3 (already in Z as a claim): the factor-of-five is the canyon penalty our
  low-rise grids do not pay, which is why RLINE is the admissible kernel here and a canyon model is not required -- the number now has its page.
- Jiang et al., ch. 1 (p. 30) and Tarin-Carrasco et al., ch. 26 (p. 190): organic-aerosol scheme choice moves modelled PM2.5 by 0.4-1.3 ug/m3 across
  Europe; non-linear exposure-response functions (Lelieveld 2015, Liang 2018) differ from linear ones in the mortality they imply. -> 8.6 and the
  health row of tab:remedy: the delta_s of 0.5-1.0 ug/m3 we report is of the same size as the scheme uncertainty of a continental model, which is
  the scale argument for a reference-grade west-side monitor; and any health translation of delta_s should use the non-linear RR functions, not a
  linear slope.
Sentences earned: 8.5 Oath line (one) -- the two-source split is a brute-force apportionment and its linearity holds for the observed reduction range
only; 8.3 (one) -- the canyon factor of five is the penalty the open-grid receptors do not pay, with its page; 8.6 health row (one) -- translate
delta_s with non-linear RR functions. Status change: none in tab:adm.

## AE-2. Seinfeld & Pandis (2006), ch. 19 pp. 948-951 -- measurement of dry deposition and its caveats (read 2026-10-14 from disp83n2.part2)
- p. 948 (19.6.2): the gradient method infers v_g from concentrations at two heights; for v_g = 0.2 cm/s and u_* = 0.4 m/s the 2 m and 4 m
  concentrations "differ by less than 1% under neutral conditions" -- the inference needs one detector sampling both heights. The inferential method
  multiplies routine monitored concentration by an assumed v_g: "most suited when routine monitoring data are available", and its flux is only as
  good as the assumed v_g. -> 8.4 and A4: a PurpleAir pair at two heights could not resolve v_g (their precision is far worse than 1%); the only
  deposition term available to us is the inferential one, an assumed v_g on routine data, which is a modelling input, not a measurement -- hence
  a tab:pending row, not a local computation.
- p. 949 (19.7): v_g presumes a constant-flux layer -- reference height of a few metres and a flat, uniform fetch of order 100 x measurement
  height; "under very stable conditions, when turbulence may be intermittent, turbulent fluxes may become very small, and the constant-flux layer
  may be very shallow", so r_a is then hard to determine; NO2 is bidirectional at the surface (up to 50% of deposited NO2 re-emerges as NO, Meyers &
  Baldocchi 1988); similarity "weaken[s] as one moves from flat and uniform surfaces into hilly terrain", with fluxes changing over < 1 km. -> 8.3 and
  the terrain panel: the two conditions that defeat the sink's own measurement -- stable intermittent nights and non-uniform fetch -- are the two
  conditions of our receptors' night cells and 5-6 m terrace; the omitted-sink caveat of AE is therefore not fixable by a better v_g table.
- p. 950: transition periods "for several hours each day around sunrise and sunset" break stationarity and the stability functions "are not well
  defined"; surface resistance changes as stomata open and dew forms; the constant-flux assumption needs the species conservative on the
  transport timescale (Pandis & Seinfeld 1990). -> 8.4.2 and Fig. 17: the gate-hours edges (06:00, 18:00) coincide with the transition periods in
  which neither the Turner class nor v_g is defined -- one more reason the hour-of-day split of Fig. 17 should treat 05-08 and 17-20 as their own
  bins rather than as day or night.
- p. 949 (lead resuspension): deposition-then-resuspension of automobile lead, with soil depletion lifetimes "more than a century" (Harris &
  Davidson 2005). -> the moss haul-road twin (AD): road-dust resuspension is the mechanism the twin's covers address and the one our PM2.5 on
  the legacy streets cannot distinguish from exhaust; a note for the measures table, not a sentence yet.
Sentences earned: 8.4 (one) -- the deposition term is inferential, an assumed v_g on routine data, and the conditions that defeat its measurement
(intermittent stable nights, non-uniform fetch) are the receptors' own, so it is a pending input and not a local computation; 8.4.2 (one) -- the
sunrise and sunset transitions are hours in which neither the stability class nor the sink is defined, and the hour-of-day analysis should bin them
apart. Status change: none.

## AI. Thunis et al. (2019), Source apportionment to support air quality planning, Environment International 130:104825 (pulled by TL 2026-10-14; read the same day)
Supersedes the second-hand reading of its properties in AG-2 (via Theobald). The paper names three criteria, not four: components must be
unambiguous (relate to one source), additive (the parts sum to the whole), and dynamic (reflect the effect of an emission change); Theobald's
"linearity" is the condition under which brute-force methods meet them, not a fourth criterion. Three method families: increments (INC, a
downwind-minus-background difference), mass-transfer contributions (MT, receptor or tagging models), and emission-reduction impacts (ERI,
brute force), with ERI-LOW ("source allocation") the regime where reductions are small enough that interaction terms vanish and ERI-HIGH the
zero-out end. Their findings and ours:
- For linear species -- primary PM is the named example -- contributions and impacts "provide similar responses over the entire range of
  emission" and both meet all three criteria; increments do not, because they need zero city spread and equal background, "contradictory
  constraints" on the two sites (Sec. 3.4-3.5, Figs 7-8). -> 8.5 and tab:attrib: the two-source split is an ERI on a mostly primary increment,
  so it is unambiguous, additive and dynamic over the observed range; the port-sector-minus-other contrast, by contrast, is an *increment* in
  their sense, and its validity as an attribution rests on the two increment assumptions -- which A1 (sector exchangeability) and A3 (background
  validity via ty) are, stated in our vocabulary. That is a sharper statement of what A1 and A3 do than the TeX now carries.
- The increment assumptions cannot be tested by measurement, only by modelling (Sec. 4.1); measured increments differ by a factor of 2 with the
  choice of background station. -> the ty sensitivity already run (none / ty / loo) is the test their Sec. 4.1 asks for, and the three regional
  terms should be presented as that test.
- Non-linear interaction terms "cannot be attributed unambiguously to one source" (eq. 1); the threshold alpha_t between LOW and HIGH is found
  by checking that impacts are constant across reduction levels and additive across sources; for yearly PM in the Po valley alpha_t ~ 50%, smaller
  for daily values (Sec. 4.3). -> 8.5 Oath: the two-source split's range of validity is the observed Brampton reduction (25% below 2024 in winter
  2025-26), which is inside the yearly alpha_t and at the edge of a daily one -- state it as a monthly, not daily, attribution.
- "Effective policies are not necessarily the ones tackling the most dominant emission source but those tackling the substance that is most scarce
  or binding" (Sec. 6). -> 8.6: for a primary increment this reduces to the dominant source; the sentence is worth one line in 8.6 because the
  NO2 analogue (S12) is the non-linear case where it does not.
Sentences earned: 3 Identification (one) -- A1 and A3 are the two assumptions under which a measured sector increment is an unambiguous, dynamic
component (Thunis 2019, Sec. 3.4); 8.5 Oath (one) -- the two-source split is an emission-reduction impact on a primary species, valid as a monthly
attribution inside the observed reduction range. Bibitem to add: thunis2019. Status change: none.

## AJ. Neitlich, Ver Hoef, Berryman, Mines, Geiser, Hasselbach & Shiel (2017), PLoS ONE 12(5): e0177936 -- the twin in its authors' words (pulled by TL 2026-10-14; read the same day)
What the textbook summarised at P = 0.118 (note AD, p. 269) is here a Bayesian spatial regression with stratum-wise posterior predictions, and
the result is not non-significant at all once the question is asked by stratum.
- Design (pp. 6-9): 2006 resample of 107 sites on twelve non-linear transects at 10, 50, 100, 300, 1000, 2000, 4000 m, an `autocorrelation
  plot' 10-20 m from a far plot on each transect "to help model fine-scale spatial autocorrelation", two reference groups >= 40 km off; the
  2001 design (Hasselbach 2005) used different strata, so both years are fitted to one prediction grid of 2,374 points in five strata (0-100,
  100-2000, 2000-4000, 4000-5000 m, and the southern reference). Model (eq. 1): log Y = b0 + b1 d + b2 s + b3 d s + U_site + Z_spatial + e, exponential
  covariance, flat priors on b, reference prior on the four variance parameters, 200 retained MCMC draws; prediction surfaces simulated per draw and
  block-averaged per stratum; change and percent change computed per draw; "probability of decrease" = share of draws with negative change.
- Result (Tables 4-7): Pb slope steepened from -0.516 to -0.622 in log Pb per log metre; stratum 1 (0-100 m) Pb fell 366 -> 199 mg/kg (-45%,
  Pr(decrease) 100%), strata 2-4 fell 40-46% at Pr 100%, the reference stratum 5 fell 18% at Pr 85% with an interval spanning zero. The north
  side (downwind in the eight winter months) stayed 46-74% above the south, and in stratum 1 the N/S ratio rose from 1.5 to 1.8 -- the nearest
  band improved least where the flux was largest. Production did not fall over the period (1.2 Mt in 2001, rising 130-175 kt), so the decrease
  is not a throughput effect; the interventions were a fleet with hydraulically sealed lids (2001), enclosed loading and conveyors (2003), summer
  truck rinsing, traffic segregation, CaCl2 dust palliative.
- The sentence for us: the textbook's P = 0.118 is the year coefficient of one pooled OLS/REML fit; the authors' own answer is a stratum-wise
  posterior contrast with Pr(decrease) = 1.00 in every road stratum and ~0.85 in the reference stratum. The two are not in conflict -- one is a
  global year effect, the other a set of local differences on simulated surfaces -- and the second is the form that resolves the first. -> 8.5.1:
  this is precisely why a polygon-wise contrast on simulated surfaces (note AD's last sentence) is the target form for post26 - ctrl25 once the
  perimeter streets fix the polygons; a single delta_s per receptor is the P = 0.118 form of our question.
- Also for us: the intervention bundle is several measures at once with no between-measure attribution attempted -- the authors write "appear to
  have resulted" and leave the components joint; the 2004-05 uptick at the mine site tied to a traffic increase is their one dated, single-cause
  observation. -> 8.6: the measures table should expect joint, not per-measure, attribution from any before/after design, which is what the
  joint-gain predicate already assumes.
Sentences earned: 8.5.1 (one) -- the twin's authors answer their before/after question stratum by stratum on simulated surfaces, with
Pr(decrease) = 1.00 within 4 km of the road and 0.85 at the reference sites, where a single year coefficient had read P = 0.118; 8.6 (one) --
the twin attributes its decrease to a bundle of measures jointly, as this report's joint-gain predicate does. Bibitem to add: neitlich2017 (and
hasselbach2005 when its design pages are read). Status change: none.
## AK. Hasselbach et al. (2005), pp. 214-217 and 225-228: sampling, variance decomposition, and residual diagnostics
Read from the supplied full article on 2026-10-14. DOI 10.1016/j.scitotenv.2004.12.084.

The source distinguishes directional concentration gradients from residual anisotropy. Its log-response model includes log road distance, log port distance, side of road, and interactions. Q-Q checks supported approximately normal residuals; AIC supplied no evidence of residual anisotropy (p. 217). Thus note AD's directional-dependence discussion does not license imposing anisotropic residual covariance on CEAR. Diagnose the residuals after the mean structure, and preserve uncertainty if a four-receptor configuration cannot discriminate covariance models.

Sampling deliberately separates covariance scales. Random nearby duplicates below 99 m were placed at 40% of primary points; close field duplicates were taken in 9% of grid cells (p. 214). There were 226 moss samples at 151 grid cells. Laboratory repeats informed measurement-error variance, which was separated from microscale variance in the nugget; the prediction distribution removed the measurement-error component (p. 217). Four sparse receptors do not provide that variance identification by themselves.

For each of 200 conditional simulations, predictions were back-transformed, threshold exceedance proportions were computed by stratum, and each proportion was multiplied by that stratum's area. Quantiles across those area estimates supplied uncertainty (p. 217). This is a method for future polygon estimates, not justification for mapping an hourly receptor coefficient to every household now.

Subsurface soil concentrations supplied a competing-source check: their lack of a matching road-distance gradient contrasted with the moss gradient (pp. 220-221). The distant northern deposition remained source-ambiguous because mineralized surface deposits could also contribute, and sparse sampling enlarged prediction error (pp. 227-228). CEAR likewise needs distinct statements for an observed contrast, its spatial extent, and its source.

### Corrections to NIGHT_GRID_v02_SPEC and previous notes
- hh_night_grid.py v0.1 already defines and exports summer24, although its drawn panels compare ctrl25 and post26. The omission is in the plotted comparison and reported post contrasts, not in the window definitions.
- Correlated streets do not invalidate a marginal bootstrap interval for an individual street. Shared resampling is required for jointly interpreted contrasts, cross-street differences, and combined quantities. Separability is not a prerequisite for those block-bootstrap estimands.
- Cross-covariance asymmetry describes lead-lag structure; it does not identify a causal ordering. The new covariance outputs are exploratory, conditional on window standardization, not a formal composite-null separability test.
- Fixed dawn/dusk clock bands are sensitivity bins. They are not measured solar transitions; matching them to sunrise/sunset would require an astronomical timestamp calculation and a stated site/timezone.
- A bootstrap percentile interval on a window mean does not generally recover daily sd by multiplying its half-width by sqrt(n)/1.96. The existing power-map approximation needs a direct daily-dispersion check before it supports detectability or minimum-diversion fractions.
- The P=0.118 in the textbook and the 2017 stratum-wise posterior contrasts are different analyses; establish their data/model correspondence before treating the latter as a resolution of the former.

No CEAR statement changes status from this reading. Candidate writing: directional mean structure and residual anisotropy are separate hypotheses; local evidence does not supply a polygon-scale posterior without an explicitly fitted prediction model.
## AL. Paciorek (2010), Statistical Science 25(1), 107-125: scale, confounding, and the limits of covariance adjustment
Read from the supplied primary article; DOI 10.1214/10-STS326.

Section 2.3, equation (5), pp. 110-111: with exposure X and omitted confounder Z sharing a spatial range, the fitted GLS coefficient has bias rho (sigma_z/sigma_x) beta_z, the same bias as OLS in that setting. Knowing the covariance parameters does not remove this omitted-variable bias.

Pages 111-115: for X = X_c + X_u, bias reduction through the spatial residual model depends on unconfounded exposure variation at a finer scale than the confounder. The decomposition and independence of X_u are assumptions, not consequences of splitting a covariate into sector and within-sector terms. Earlier note AH's application of that decomposition to CEAR should therefore be retained only as a candidate sensitivity design, not an established identification result.

Section 2.6, p. 117, and Discussion, p. 122: sandwich uncertainty estimation can address residual correlation under its conditions but does not itself remove omitted spatial confounding. CEAR's dependence checks, CR1/DK errors, model specification, and causal assumptions require separate statements.

Case study, pp. 120-121: an apparently flat residual semivariogram coexists with residual spatial structure visible through a spatial smooth. Large individual nonspatial variation can mask a spatial component that is small relative to overall noise yet large relative to the exposure effect. Failure to detect residual dependence is not proof of independence or absence of confounding.

Implication for the count audit: the new covariance diagnostics assess dependence on specified temporal scales. They cannot establish that shared port activity, route destinations, weather, or unobserved operating schedules have been controlled. A separability result, even if supported by a later formal test, would not decide S4.

Candidate sentence for the report, not yet spliced: correction of the sampling uncertainty for dependence does not identify the source of the contrast; that attribution additionally requires control of confounding at the spatial and temporal scales shared by exposure and outcome.

No new local result and no status change.
## AL-2. Paciorek (2010), pp. 119-123: precision, a hidden residual field, and aggregation

Section 3.3 separates true and naive OLS variance. Uncertainty distortion depends on
both residual and exposure scales; the question is not solely whether residuals are
correlated. Section 4's birthweight example contains an apparently flat semivariogram
while a spatial smooth reveals variation that is small relative to individual noise but
large relative to the estimated pollution effect.

The Discussion (p. 123) warns that aggregation removes fine-scale exposure variation,
reducing the opportunity to distinguish exposure from a spatially patterned confounder.
It also warns that measurement error becomes especially consequential when inference
relies on fine-scale exposure variation. These are separate hazards: an hourly-to-daily
summary may improve stability of the error model while removing variation needed for
identification. Daily aggregation therefore requires an estimand statement, not just a
normality check.

For CEAR, retaining station and direction in the night-share outputs preserves some
heterogeneity; it does not establish that this heterogeneity is unconfounded. The new
window/half-window and block-length comparisons are diagnostic sensitivity analyses.
They neither manufacture a route sample nor identify hourly truck composition from
all-vehicle volume shares. No statement changes status from this reading.
## AM. Zhang, Gong, Padro, and Barrie (2001), Atmospheric Environment 35, 549-560: field constraints on particle deposition
Read the supplied primary article, especially pp. 549-556 and the model-assessment section.

The accumulation-mode deposition minimum is not evidence that the sink is negligible. The introduction reports model uncertainty spanning 2-3 orders of magnitude for 0.1-1 micrometre particles and field measurements exceeding earlier theoretical predictions, especially over rough vegetated surfaces. Reported mean fine-particle deposition velocities over vegetation are commonly 0.1-1.0 cm/s, with some field observations larger (pp. 550-554, Table 4). This qualifies the earlier AE interpretation of a small accumulation-mode sink.

The parameterization includes Brownian diffusion, impaction, interception, gravitational settling, rebound, and hygroscopic growth. Its inputs include particle size and density, friction velocity, stability, roughness, collector characteristics, land use, season, and relative humidity. A bulk PM2.5 time series plus an hourly wind class cannot uniquely supply those inputs.

Land-use deposition is computed for each category present in a model cell and area-weighted. That supports a future land-cover-conditioned sensitivity calculation once the input crosswalk is explicit; it does not validate transferring forest-canopy values directly to an urban receptor fence.

Assessment uses empirical models and assumed size distributions because directly comparable observations were limited. The paper notes that daily-average agreement can coexist with differences in hourly behaviour under stable versus unstable conditions (p. 556). A daily fit therefore cannot certify the hourly mechanism used to interpret the night-share plot.

Candidate writing: the accumulation-mode minimum constrains the shape of the deposition-size relation, not its local magnitude; the omitted sink remains a sensitivity term until particle and surface inputs are specified. No local deposition flux was measured, and no CEAR attribution status changes.
## AN--AZ. Method and data notes of 2026-10-14 (AN, AO, AP, AQ, AQ, AR, AR, AS, AT, AU, AV, AW, AX, AY, AZ) moved to METHOD_NOTES_v1.md; this file is the literature log (page-anchored, quoted).

## BA. Seinfeld & Pandis, dispersion and deposition pages read whole from the frequency comb (text_lit/extracts/..._disp83c.part2.txt; pp. 772, 875, 921, 956, 977, 989, 1244) -- CEAR v1.0.23, 2026-10-14, Fable
Return to the reading programme of record: pages chosen by hh_reading_terms / hh_reading_graph, read from the extract on main, quoted and
page-anchored, each with the sentence it earns in the TeX. (Sections AN--AZ of this file are method and data notes written under the
wrong heading; hh_notes_split.py moves them to literature/METHOD_NOTES_v1.md and leaves a pointer here.)

p. 772 (16.4.3--16.4.4). "Use of the equations derived in this section requires estimation of the Monin--Obukhov length L ... The simplest
approach based on the Pasquill stability classes will be discussed in the next section." "The applicability of the velocity profiles
discussed in this section is limited to only the lowest 10--15% of the planetary boundary layer, in which wind direction does not change
significantly with height. Observations suggest that for unstable conditions the wind speed is rather uniform above this surface layer."
"The Monin--Obukhov length L is not a parameter that is routinely measured. ... Pasquill (1961) proposed a discrete atmospheric stability
classification scheme that was later modified by Turner (1969). The scheme relies on observations of near-surface (10 m) wind, solar
radiation, and cloudiness." Earns (8.3, stability paragraph; already in v7.100h as the Turner sentence): the one addition is the unstable
case -- above the surface layer the wind is "rather uniform" under convection, so the midday maximum at 1002 is transported by a wind the
10-m KSAV reading represents better than it does the stable night, which is the hour the kernel misfits (tab:refit). One sentence, 8.3.

p. 875 (18.8--18.9.1). "the statistical theory should be suitable for describing the spread of a plume in the crosswind direction
regardless of the height but for vertical spread only in the early stages of travel from a source considerably elevated above the ground."
"the theories we have discussed are based on predicting the ensemble mean concentration <c>, whereas a single experimental observation
constitutes only one sample from the hypothetically infinite ensemble" (the C6 window-mean sentence of note S stands). "This fact, although
strictly true only in the case of stationary, homogeneous turbulence, serves as the basis for a large class of atmospheric diffusion
formulas in common use." Earns (8.3, kernel paragraph), new: the RLINE kernel's sigma_y rests on the regime the statistical theory covers
(crosswind, any height); its sigma_z for a ground-level line source does not -- vertical spread from a ground source is the inhomogeneous
case the theory excludes, which is why RLINE's sigma_z is empirical (Venkatram 2013) and why the stability-class misfit sits in sigma_z,
not sigma_y. One sentence, beside the exponential-decay sentence.

p. 921: reference list of ch. 18 (Pasquill 1971, 1974; Nieuwstadt 1980 "Application of mixed layer similarity to the observed dispersion from
a ground level source"; Myrup & Ranzieri 1976, the Caltrans diffusivity scheme; Lin & Hildemann 1997, analytical ADE with dry deposition).
Earns: three entries for REFERENCES_TO_GET -- Nieuwstadt 1980 (ground-level source under mixed-layer similarity is the convective case the
kernel lacks), Myrup & Ranzieri 1976 (a transportation agency's own diffusivity scheme), Lin & Hildemann 1997 (deposition in the ADE, the
sink the kernel omits). No TeX sentence.

p. 956 (20.1): the four-phase framework of wet removal (air, cloud droplets, aerosol, rain), eq. 20.1. Earns nothing for a dry summer
record; noted so the next comb does not re-select it.

p. 977 (20.4--20.5). "For less soluble gases like SO2, uptake is a complex function not only of species properties and cloud droplet
distribution, but also of other species that may participate in aqueous-phase reactions (e.g., H2O2) or control the cloud droplet pH
(e.g., NH3)." "nucleation scavenging ... often incorporating in cloud drops most of the aerosol mass. ... interstitial aerosol collection
by cloud droplets is a rather slow process". Earns (8.4.5): the SO2 record at 1002 is read on non-precipitating hours; on a raining hour
the tracer is partly in the droplet phase and the hourly SO2 is not the stack's emission, so the storm mask (28/17/0 h) is a condition of
the SO2 reading as well as of the PM one. One clause, where the mask is cited.

p. 989 (20.6.2--20.6.3), beyond note S. "Let us ... assume a dry deposition velocity of SO2 of 1 cm s-1 as a representative value" ; "on an
annual basis, dry deposition of sulfur exceeds wet deposition in near-source regions (corresponding to high SO2 concentrations) and is
comparable to wet deposition farther from source regions." "the aqueous-phase pathway is estimated to be responsible for more than half of
the ambient atmospheric sulfate concentrations ... gas-phase daytime SO2 oxidation rates are ~1--5% per hour, while a representative
in-cloud oxidation rate is ~10% per minute for 1 ppb of H2O2." "Pandis et al. (1992) estimated that more than half of the sulfate in a
typical aerosol air pollution episode was produced inside a fog layer the previous night." Earns (8.4.5, two sentences): (i) 1002 at
1.6 km is a near-source receptor in Schwartz's sense, where the sulfur leaves by dry deposition at ~1 cm/s rather than by rain, so the SO2
decline after 2025-09 is a decline in what arrives, not in what is removed; (ii) a fog-processed sulfate night is the one route by which the
mill's SO2 could have reached the PM2.5 record, and it is a nocturnal, humid, episodic route -- which the SO2 ceiling (hour-level,
episode-organised) is the right instrument to look for and the window mean is not.

p. 1244: index page; the back-matter filter passed it because its first line is "Index Term" (the v0.4.4 defect of note R, still open).

Status in tab:adm: none changes. Sentences owed to the TeX: four (8.3 x2, 8.4.5 x2) plus one clause; they go in with the next anchored
patch once the stability paragraph's current line is pasted (it has moved since v7.100h).
## BB. Mensink & Matthias (eds.) 2021, third comb (disp83l.part2: pp. 285, 310, 326) -- CEAR v1.0.23, 2026-10-14, Fable
Read from text_lit/extracts on main. Chapter authors are the citation, not the editors (note W's rule).

p. 285 -- Heinold, Weger, Knoth, Schrödner, Müller, Tõnisson (TROPOS), "High-Resolution Air-Quality Modeling in Urban ...", COSMO-MUSCAT
nested in an urban CFD solver, Leipzig, spring 2019. "obstacles are represented by permeability fields, which allows spatial resolutions
that can be significantly lower than needed to explicitly resolve buildings." "The levels of PM10 and NO2 are matched well by the model at
the urban background stations, as well as the concentration of PM10 in the city center. However, the observed values of NO2 and O3 are
underestimated, in particular, at high traffic locations. This requires further analysis. A likely reason is a still too coarse horizontal
resolution". Earns (tab:remedy, Google fields row, one clause): a research-grade nested system with explicit buildings still underestimates
NO2 at high-traffic sites and names resolution as the likely cause, so the Google air-quality field's failure on the west-side cluster is
the generic failure mode of gridded products at the kerb, not a defect peculiar to the vendor. Already drafted in note W for 8.2.2; this
page gives the quotation.

p. 310 -- Toscano, Mele, Murena, "A CFD Model to Assess the Impact of Cruise Ship Emissions in the Port of Naples". "The presence of
buildings very near to the docks can modify significantly the wind field and, as a consequence, the transport of pollutants emitted when
ships are at berth. Models (Calpuff, SPRAY) normally adopted to assess the impact of ship emissions do not take in account this effect."
Domain "about 7 km2 x 1 km height with 10 million cells", unsteady SAS turbulence; "the impact of SO2 emissions on seafront building facades
and inside the port area are evaluated. Some differences between the results of the CFD model and those obtained by CALPUFF are observed."
Earns (8.2.2, one sentence, the one note W promised): the vessel-call null at 1002 is a null on the regional SO2 term and not on the berth,
because a hotelling plume is shaped by the dock-side buildings that the Gaussian and puff models omit and the Naples CFD retains, and 1002
at 2.4 km from the Ocean Terminal wharf is outside the building-scale domain in which that shaping is decided. Bib: toscano2021 (chapter),
mensink2021 for the volume.

p. 326 -- Duchêne et al. (RMI), statistical-dynamical downscaling of a regional climate model to an urban land-surface model, Brussels,
urban heat island validation. Earns nothing for this report: climate-projection downscaling, not dispersion. Noted so the comb does not
re-select it; the "validation" term that selected it is the proceedings' generic vocabulary.

Status in tab:adm: none changes. Sentences owed: one to 8.2.2 (p. 310), one clause to tab:remedy (p. 285); bibitems toscano2021,
heinold2021. Next in the queue: Stull ch. 19 pp. 742--758 (met83d.part2) for the plume-rise and footprint pages that section U opened.
## BC. Stull, Practical Meteorology (2015), ch. 19 Pollutant Dispersion, pp. 742, 749, 750, 751 (met83d.part2; pp. 735 and 757 are exercise pages) -- CEAR v1.0.23, 2026-10-14, Fable
Closes the reading section U opened (pp. 742--751 were summarised there from the extract head; this is the full read, quoted). Bib: stull2015,
owed since U (the TeX key in use is stull1988).

p. 742 (Turbulence statistics). "M is the mean wind speed [usually averaged over time (~30 min) or horizontal distance (~15 km)], and M' is
the instantaneous deviation from the mean value." "the wind speed that affects the pollutant plume must be defined as an average speed over
the vertical thickness of the plume." Sample application: sigma_v = 1.61 > sigma_w = 1.0 "therefore Anisotropic in the y-z plane"; "In this
example is greater spread in the crosswind direction than in the vertical direction, hence dispersion looks like the 'statically stable' case
plotted in Fig. 19.2. By looking at the spread of a smoke plume, you can estimate the static stability." Earns (8.4.2, the one-minute wind
panel): the ratio sigma_v/sigma_w is itself a stability reading, so the lateral-turbulence variance the one-minute ASOS supplies is half of
a stability classification the kernel could use in place of Turner's class, the vertical half being the term no surface station gives.
One sentence.

p. 749 (Plume rise). Neutral: z_CL = z_s + [a l_m x + b l_b x^2]^{1/3}, a = 8.3, b = 4.2, "the plume centerline keeps rising as distance from the
stack increases. It ignores the capping inversion at the ABL top". l_m = W_o R_o / M, l_b = W_o R_o |g| dtheta / (M theta_a). Stable:
z_CLeq = z_s + 2.6 [l_b M / N_BV^2]^{1/3}. Worked stack: W_o 20 m/s, 200 C, 250 g/s SO2, z_s 75 m, R_o 2 m, M 5 m/s; l_m = 8 m, l_b = 3.87 m;
stable at 5 K/km: dz_CLeq = 216.7 m, z_CLeq = 291.75 m. "The actual plume centerline does not reach the equilibrium height instantly."
Earns (8.4.5, the mill as source): a kraft-mill recovery stack of this order rises two to three hundred metres above its top under stable
stratification and keeps rising under neutral, so its ground footprint at 1.6 km is the near field of an elevated release, consistent with
the midday-maximum diurnal of the exceedances (fumigation of an elevated plume) and inconsistent with a ground-level source; the sentence
cites the worked case as an order-of-magnitude analogue, not as the mill's own parameters, which the record lacks. One sentence.

p. 750 (Gaussian concentration distribution). "For neutral and stable boundary layers (PG types C through F), the sizes of turbulent eddies
are relatively small compared to the depth of the boundary layer. This simplifies the problem by allowing turbulent dispersion to be modeled
analogous to molecular diffusion." Eq. 19.21 at z = 0: "The pattern of concentration at the ground is called a footprint." "The above two
equations assume that the ground is flat, and that pollutants that hit the ground are 'reflected' back into the air. Also, they do not work
for dispersion in statically unstable mixed layers." Procedure: sigma_v^2, sigma_w^2 from the ABL chapter; sigma_y, sigma_z from Taylor's
statistical theory (eqs. 19.13); z_CL from plume rise; then 19.20/19.21. Earns (8.3, stability paragraph, one sentence): the Gaussian
footprint is a C--F object by construction, with total reflection at the ground, so the A--B cells of tab:pgclass and the kernel's omitted
sink are two faces of one limitation -- the form neither disperses convectively nor deposits.

p. 751 (Unstable boundary layers). "During conditions of light winds over an underlying warmer surface (PG types A & B), the boundary layer
is statically unstable and in a state of free convection." "some of the emissions are by chance emitted into the updrafts of passing
thermals, and some into downdrafts. Thus, the smoke appears to loop up and down". "This description works only if variables are normalized
by free-convection scales." "non-local dispersion by large convective circulations in the unstable boundary layer works completely
differently than the small-eddy dispersion in neutral and stable ABLs." Earns (8.3, same sentence as p. 750 or its neighbour): the midday
maximum at 1002 and the A--B receptor hours are the w*-scaled regime, in which the kernel's Gaussian form is not an approximation but the
wrong model; the one-minute panel's sigma_w is the input that regime needs and the kernel does not take. One clause.

Exercise pages 735 and 757 earn nothing (problem sets; the comb selected them on 'standard deviation', 'plume centerline' density) -- noted
so the next terms build down-weights pages whose lines begin with 'A\d+' or 'E\d+'.

Status in tab:adm: none changes. Sentences owed: 8.4.2 (sigma_v/sigma_w as a stability reading), 8.4.5 (elevated-release footprint
analogue), 8.3 (Gaussian footprint as a C--F object; convective regime as the wrong model, one clause); bibitem stull2015. Queue next:
Zimmerman & Ver Hoef stat85d/stat85d2 (the targeted comb of 10-14 that AF read in part) and Schulte & Venkatram disp83 (never read whole).
## BD. Schulte & Venkatram, Urban Transportation and Air Pollution (2018), disp83.part1: pp. 17, 87, 89, 95, 97, 103, 104, 108, 112, 117 -- CEAR v1.0.23, 2026-10-14, Fable
The book the kernel descends from (RLINE's authors), read whole from the frequency comb for the first time; earlier citations (p. 87 h_0, Ch. 3--4)
came from the terms table, not from the page. Bib key in use: schulte2018.

p. 17 (Introduction). Chapter 3 is "a prerequisite for understanding the formulation of plume spreads in models such as AERMOD ... and RLINE
(Snyder et al., 2013; Venkatram et al., 2013)"; Chapter 4 "deals with how the basic highway model can be modified to account for the impact of
roadside barriers, both solid and vegetative"; the authors "present the evaluation of these models with observations to (1) show that the
models provide estimates of real world concentrations and (2) provide the model user with the estimates of model uncertainty." Earns
nothing new; confirms the lineage sentence in 8.3.

p. 87 (Highway model). "this effect is included through an initial vertical plume spread, which is approximately taken to be the height of the
vehicles because vehicle wakes tend to mix pollutant emissions over this height": sigma_z,hwy^2 = h_0^2 + sigma_z^2 (eq. 4.8). "The initial
source size becomes important when the models are used to estimate concentrations very close to the road, where the standard plume spread
equations may be unrealistically small". Parallel-wind limit: the cos(theta) denominator is regularised; "this approach has an error of less
than 25% when theta approaches 90". "Under low wind speeds, horizontal meandering of the wind spreads the plume over large azimuth angles,
which leads to concentrations at receptors upwind relative to the vector averaged wind direction." Earns (8.3, the h_0 sentence already
cites this page): one clause -- the parallel-wind regularisation carries up to 25% error at theta -> 90, which is the geometry of the I-516
and SR 21 axes seen from the west-side receptors, so the kernel's own authors bound its error at exactly the bearings tab:bridge fits.

p. 89 (Evaluation). "Results from the highway model compare very well with ... a 1:150 scale wind tunnel model of a 6-lane divided highway
(Heist et al., 2009)" and "the Idaho Falls tracer study (Finn et al., 2010) ... a 54 m-long sulfur hexafluoride tracer line source release
positioned 1 m above ground level"; "the observations remain within a factor of two of the model estimates. Overall, there is very little bias
in the model and very good correlation." Earns (8.3): the kernel's pedigree is a factor-of-two agreement on a flat plain and a wind tunnel;
nothing in its validation set is a port arterial under a sea-breeze regime, so the factor of two is the floor of its uncertainty here, not
the ceiling. One sentence, kernel paragraph.

p. 95, 97 (Barriers). Recirculation zone "about 6 barrier heights" behind a single barrier, "4 barrier heights downwind of the upwind barrier
when there are barriers on both sides"; "the flow in the recirculation zone is directed toward the upwind barrier close to the highway
surface ... also observed in street canyons on the leeward side". Upwind-barrier model: emissions inside the recirculation zone "originate
from a line source located on the upwind barrier at half the height of the barrier". Earns (tab:remedy, the barrier row, one clause): a
sound wall between Louisville Road and the Ogeecheeton lots is modelled as a raised line source at half wall height with a six-height
recirculation zone, so the receptor side of such a wall is the lee of a canyon, and the wall's benefit is a function of wind direction, not a
constant.

p. 103--104 (Solid-vegetation barrier, Sacramento 2016). sigma_w downwind of the solid-vegetation barrier "25% smaller than ... downwind of the
solid barrier"; "The average concentration downwind of the solid-vegetation barrier was 13% lower than the corresponding value downwind of the
solid barrier. Although the vegetation enhanced the mitigation effect of the solid barrier, this was not the case for all of the observed
data." "Vegetation decreases downwind turbulence levels, which can lead to higher concentrations relative to those measured next to a road
without barriers." Summary: "sigma_z = h_0 + sigma_w x / U ... the product sigma_z U varies linearly in the absence of h_0." Earns (tab:remedy,
vegetation row -- the second source note W asked for beside Cesari): a vegetation barrier cuts 13% on average and raises concentrations
when it damps turbulence more than it lofts the plume, so the row's status is conditional on the measured sigma_w, which the one-minute
panel supplies at KSAV and no instrument supplies at the fence. One sentence. The summary form sigma_z = h_0 + sigma_w x/U is the kernel in
one line: its three inputs are h_0 (vehicle height), sigma_w (the term the record lacks) and U at the surface -- which is the (u_*, L)
indictment of 8.3 said in the authors' own variables. One clause, 8.3.

p. 108: reference list (Kalthoff 2005 vehicle-induced turbulence; Schulman 2000 PRIME; Steffens 2014 roadway configurations; Tong 2016
vegetation barrier designs; Venkatram & Horst 2006; Venkatram 2013 wind direction). Earns: Kalthoff 2005 and Steffens 2014 to
REFERENCES_TO_GET (vehicle-induced turbulence is the physical content of h_0).

p. 112 (Buildings). "AERMOD ... incorporates the effects of buildings at the neighborhood and city scale ... uses the city population to
estimate the enhanced positive heat flux and the increased boundary layer height"; "PRIME is designed for isolated point sources near single
buildings and thus is not applicable to estimating the impact of buildings on dispersion of roadway emissions at the street scale";
"Street canyons are streets with tall buildings on either side"; street-scale resolution "10--100 m". Earns (8.3, beside the Haeger-Eugensson
open-road sentence, one clause): the regulatory model's building treatment is a population-scaled night heat flux and a point-source
downwash scheme, neither of which is a street-scale object, so the open-road reading of the west side rests on the receptors' own geometry
and not on a model that could have represented a canyon had there been one.

p. 117: urban canopy layer modelled "using concepts similar to those of forest canopies" (truncated). Earns nothing.

Status in tab:adm: none changes. Owed: 8.3 (factor-of-two pedigree sentence; parallel-wind clause; sigma_z = h_0 + sigma_w x/U clause;
AERMOD-buildings clause), tab:remedy (barrier clause, vegetation sentence); all cite schulte2018 with pages. Next in the queue: disp83.part2
(pp. 117 onward, the canyon model), then Zimmerman & Ver Hoef stat85d.
## BE. Schulte & Venkatram (2018), disp83.part2: pp. 117, 121, 123, 125, 141 -- the street-canyon chapter -- CEAR v1.0.23, 2026-10-14, Fable
p. 117 (Urban canopy). "these models predict an exponential variation of the wind speed with height (MacDonald, 2000): U(z) = U_H e^{(z-H)/l}";
the street canyon as "a prototypical building block of the urban environment ... buildings all the same height and no gaps"; "Depending on
the aspect ratio ... and the rooftop wind speed and direction, a recirculating vortex flow can develop within the street (Oke, 1988)."
Earns (8.3, the open-road sentence, one clause already implicit): the canyon object requires uniform height and no gaps; the west-side
blocks have neither, so the fivefold Haeger-Eugensson penalty is not available to them even in principle.

p. 121. "Well-known street canyon dispersion models have been evaluated mostly with data collected in European cities, where medium density
urban streets tend to closely approximate the ideal street canyon. Dense urban cores within the United States have significant spatial and
building height variability, putting into question the applicability of the street canyon dispersion models". "there is little consensus
on the meteorological variables that are most relevant for application to near-road dispersion model parameterizations." The canonical
split: a "recirculating" contribution (vortex trapping, both sides) and a "direct" contribution (leeward side). Earns (8.3): the
no-consensus sentence is the published form of the (u_*, L) indictment -- the field itself has not settled which surface variables govern
near-road dispersion, so the kernel's misfit is a shared ignorance, not a local defect. One sentence, kernel paragraph, beside the
factor-of-two pedigree.

p. 123 (Gottinger Strasse). Emission factors "0.465 and 6.18 g/km of NOx for passenger cars and trucks" (EMFAC 2007): the truck factor is
13 times the car's; "We treat the rooftop concentration as the urban background, so that the difference between street and roof
concentrations is the local contribution". Eq. 5.4: C = sqrt(pi) q / (W sigma_ws) ln(1 + sigma_ws W/(h_0 U_s + sigma_ws w)); when sigma_ws w/(U_s h_0) >> 1,
C = sqrt(pi) q / (W sigma_ws) (5.5), "insensitive to the initial vertical plume spread". Earns (8.2 / tab:heavydose remark): the 13:1 NOx
factor is why a heavy-class count and not an all-vehicle count is the dose variable, and why a 2% share of heavy vehicles can be a fifth of
the roadway's NOx -- one sentence where the class 8--13 choice is stated. And: beyond the near field (sigma_ws w >> U_s h_0) the
concentration no longer depends on h_0, so the kernel's h_0 sensitivity is confined to the first tens of metres, which the receptors
(200 m and more) are outside. One clause, 8.3.

p. 125 (OSPM). sigma_z = h_0 + sigma_ws x/U_s (5.7); C_direct = sqrt(pi) q/(W sigma_ws) ln(1 + W sigma_ws/(h_0 U_s)) (5.8); C_recirc = q/(W sigma_wr)
for H >= W (5.9); U_s = U_t ln(h_0/z_0)/ln(H/z_0) (1 - 0.2 p sin Phi) (5.10). Earns nothing further; records the form the Toscano/Naples and
Haeger-Eugensson comparisons were made against.

p. 141: reference list (Vardoulakis 2003 canyon review; Soulhac 2011 SIRANE; Hanna 1989 bootstrap/jackknife confidence limits for model
evaluation; Smit 2010 emission-model validation meta-analysis). Earns: Hanna 1989 to REFERENCES_TO_GET -- the model-evaluation
confidence-limit paper is the frequentist ancestor of the interval discipline Section 8 applies, and it belongs in the error-model
reconciliation sentence beside Driscoll--Kraay.

Status in tab:adm: none changes. Owed: 8.3 (no-consensus sentence; h_0 range clause; canyon-definition clause), 8.2 (13:1 NOx factor
sentence). Queue next: Zimmerman & Ver Hoef stat85d / stat85d2 (targeted comb of 10-14), then the eight cohort keyness files for the next
--question strings.
## BF. Zimmerman & Ver Hoef (2024), stat85d2.part1: pp. 18, 24, 25, 26, 39, 118, 235, 269 -- the haul-road case read end to end -- CEAR v1.0.23, 2026-10-14, Fable
The targeted comb of 10-14 (seeds: haul road, distance from road, side of road, moss) selected the whole thread of the one published twin of
S4; notes AD, R and T had three of these pages. This is the full read.

p. 18 (1.1). "Geostatistical data ... are taken at sites that are nonoverlapping subregions ... so small relative to the spacing between them
that nothing of consequence is lost by idealizing them as individual points"; "measurements of a continuous variable at a particular time or
aggregated over time, such as the maximum ozone level recorded on a particular day at each monitoring site in a network". Earns (5, one
clause): the four receptors and the FEM are geostatistical data in the book's sense -- points, one series each -- so the kriging weights of
note R apply and areal (neighbourhood) models do not.

p. 24 (caribou forage, areal). The questions the book poses of an experiment -- treatment difference, interaction, "After accounting for the
treatment effects, is there still spatial dependence in the data, and if so, must we account for it?" -- are the questions tab:sep and the
Driscoll--Kraay bandwidth answer for the receptors. Earns nothing new; confirms the order of operations (fixed effects first, residual
dependence second) that 5 -> 7 follows.

p. 25--26 (Example 1.4). "A haul road from the Red Dog Mine traverses Cape Krusenstern to the coast ... It is theorized that dust escapes into
the environment from trucks. Mosses obtain much of their nutrients from the air, so they are ideal biomonitors". Sampling "more dense near
the road"; explanatory variables "distance from the haul road, side of the road (north or south), year of sample, elevation, slope, and
aspect". The three questions: distance relationship; north/south difference; "In response to the analysis of the 2001 data, trucks on the haul
road began using hydraulic covers rather than tarps ... did the use of hydraulic covers reduce environmental contamination?" Earns (8.1,
beside S4, replacing the one-line twin): the twin's design is this report's in every term -- a line source, a distance decay, a side term
(their north/south is this report's wind sector), a before/after intervention on how the trucks run (covers for tarps; here the connector
for the legacy route), and preferential sampling near the road (here the four west-side receptors); and its intervention question is S4's
verbatim with the nouns changed. One sentence.

p. 39 (2.2.1). C(s,s') = Cov(Y(s),Y(s')), rho(s,s'), gamma(s,s') = (1/2) Var(Y(s) - Y(s')); "the covariance function is positive definite ...
the semivariogram is conditionally negative definite". Earns nothing new (the definitions tab:sep uses).

p. 118 (4.x, OLS fit). Four intercepts: 7.426 (2001 N), 6.744 (2006 N), 7.242 (2001 S), 6.560 (2006 S); slopes -0.515 (N), -0.602 (S); "the model
explains about 89% of the variation"; residual semivariogram sill falls "about 10-fold (the sill is nearly 2.0 for the raw data, but only
about 0.2 for the residuals), but that there is still some evidence of spatial correlation in the residuals"; raw semivariogram "starts
lower, and increases more slowly, in the 45-degree direction ... because the road is oriented southwest to northeast, and we would expect
the most similar values to be parallel to the road." Earns (8.3 kernel paragraph, beside the AH anisotropy clause): the distance term
removes nine tenths of the variance and leaves residual correlation aligned with the road -- the published measurement of what tab:sep's
kappa ratio measures here, and the reason the wind-sector regressions carry Driscoll--Kraay errors rather than independent ones. One
sentence; the 89 percent is the number to quote.

p. 235 (8.8.4, REML-EGLS). With constant mean, REML gives "86.9 for the range, 121.2 for the partial sill, and 0.215 for the nugget effect.
These correspond to very strong spatial correlation, as the range and partial sill are far beyond the bounds of the x-coordinate and
response"; "the strong ridge in the likelihood between the partial sill and range parameter"; the 2006 fitted lines sit above most
observations because "the generalized residuals did not sum to zero". Earns (5 / Sensitivity B, one clause): a range and partial sill
beyond the domain is the likelihood ridge, not a finding, and the Gneiting fit of Sensitivity B is to be read with that ridge in mind --
its range parameter is identified only jointly with its sill.

p. 269 (9.12.3). "we found that the dominant effect was distance-from-road. There also appeared to be some lowering of lead concentration in
2006, possibly due to better coverings on trucks ... although the P-value of 0.118 would be judged non-significant"; conditional simulation
over five strata to make inference on the original scale, "whether or not there is a difference between 2001 and 2006 in each stratum". Note
AJ (Neitlich 2017) recorded the stratum-wise Pr(decrease) = 1.00 against the pooled P = 0.118. Earns (8.5, one sentence): the twin's own
authors move from a pooled P-value to stratum-wise posterior probabilities by conditional simulation on the fitted surface, which is the
move from tab:did to tab:pool this report made and the warrant for reading the stratified night-grid and heavy-dose contrasts as posterior
statements rather than as one pooled test.

Status in tab:adm: none changes. Owed: 8.1 (the twin's design sentence), 8.3 (89 percent / road-aligned residual sentence), 5 (two clauses),
8.5 (conditional-simulation sentence). Queue next: the eight cohort keyness files in text_lit/terms for the next --question strings, then
hh_reading_graph v0.5 (candidate set from the seeds' own pages, the Stull case of note X).
## BG. Turner, Workbook of Atmospheric Dispersion Estimates (1970), disp83b.part1: pp. 13, 16, 36, 37, 41, 42, 43 -- CEAR v1.0.23, 2026-10-14, Fable
The source the 1333 lookup, the "fumigation signature" (v7.84) and tab:pgclass descend from; cited as turner1970 since v7.84 on ch. 5 without
a page. Read from the frequency comb. OCR is rough on this scan; quotations below are checked against sense.

p. 13 (ch. 3). "These values of sigma_y and sigma_z are representative for a sampling time of about 10 minutes." "Figures 3-2 and 3-3 apply
strictly only to open level country and probably underestimate the plume dispersion potential from low-level sources in built-up areas."
"With very light winds on a clear night for ground-level sources free of topographic influences, frequent shifts in wind direction usually
occur which serve to spread the plume horizontally. For elevated sources under these extremely stable situations, significant
concentrations usually do not reach ground level until the stability changes." Lid: "Allow sigma_z to increase with distance to a value of
L/2.15 or 0.47 L ... by the time the plume travels twice this far, 2 x_L, the plume has become uniformly distributed between the earth's
surface and the height L." Wind: "a mean through the vertical extent of the plume should be used ... The surface wind is most applicable to
surface or low-level emissions, especially under stable conditions." Earns (8.3, stability paragraph): the PG curves are ten-minute
curves for open level country that "probably underestimate" dispersion from low-level sources in built-up areas -- the Workbook's own
caveat is the direction of the kernel's bias on the west side, towards too little spread and too high a near-road concentration; and the
elevated-source sentence is the physics of the midday SO2 maximum stated in 1970: under extreme stability the mill's plume does not
reach the ground "until the stability changes". Two sentences (8.3; 8.4.5).

p. 16. "three cases (where sigma_z can be expected to be within a factor of 2) should be correct within a factor of 3, including errors in
sigma_y and u." "Estimates of H, the effective height of the plume, may be in error because of uncertainties in the estimation of Delta H, the
plume rise." Earns (8.3, beside the Schulte factor-of-two): the lineage's own accuracy statement is a factor of three for the favourable
cases; the two numbers bracket the kernel's irreducible uncertainty. One clause.

p. 36--37 (ch. 4, effective height). Holland's equation, "frequently underestimates the effective height of emission; therefore its use often
provides a slight 'safety' factor"; stable conditions: "a value between 0.8 and 0.9 times the Delta H from the equation"; "The maximum
ground-level concentration occurs at some intermediate wind speed, at which a balance is reached between the dilution due to wind speed
and the effect of height of emission. This critical wind speed will vary with stability." Downwash: "The region of disturbed flow surrounds
an isolated building, generally to at least twice its height and extends downwind 5 to 10 times its height. Building the stack 2.5 times
the height of the highest building adjacent to the stack usually overcomes the effects of building turbulence." Earns (8.4.5): the
critical-wind-speed result predicts that the mill's ground maximum at 1002 sits at an intermediate wind speed, not at calm -- a testable
shape for the SO2 exceedance rose against u that tab:so2nwr's kernel in (theta, u) already holds; one sentence pointing the Epanechnikov
dimension at it. The 2.5-building-heights rule is the Toscano/Naples point in 1970 words (the berth plume is in building wake); one
clause in the vessel takeaway's neighbourhood is enough and it is already there in substance.

p. 41 (ch. 5, fumigation). Pooler's time to erode the inversion from stack top to plume top, R = 67 cal m^-2 s^-1 "as an average for
fumigation"; Hewson's K = 3 m^2 s^-1. Plume trapping: Bierly--Hewson multiple reflections between ground and stable layer; the 0.47 L / 2 x_L
approximation. Earns (8.4.5, the fumigation sentence of v7.84 gains its page): fumigation is a morning event timed by the heating rate --
the inversion erodes upward from the ground to the plume -- so the "midday maximum" at 1002 is the fumigation hour of an elevated plume
under a morning inversion, and its timing is a function of season through R, which is why the exceedance diurnal should be read by season
before it is read as one shape. One sentence; the page citation turner1970 p. 41 replaces the bare ch. 5.

p. 42--43 (sampling time; seasonal averages). "Concentrations directly downwind from a source decrease with sampling time mainly because of
a larger sigma_y due to increased meander of wind direction"; the one-fifth power law, "p should be between 0.17 and 0.2 ... applied most
appropriately to sampling times less than 2 hours"; Table 5-1, 3 min -> 1 h ratio about 0.5; "for increasing distances from an elevated
source, the ratios of peak to average concentrations observed at ground level approach unity". Seasonal average: stability wind rose,
16 sectors, "effluent is uniformly distributed in the horizontal within the sector" (Holland 1953), eqs. 5.13/5.14. Earns (8.3 and the
sector method of 5): the sector-average form of 5.13 is the ancestor of this report's 30-degree sector means -- the uniform-within-sector
assumption is Holland's -- and the sampling-time law says an hourly mean is about half the ten-minute peak at the plume axis and near
unity far from an elevated source, so the hour is the right unit for the mill at 1.6 km and would be the wrong one for a kerb receptor.
One sentence in 5 where the sector method is introduced (anchor requested), one clause in 8.4.5.

Status in tab:adm: none changes. Owed: 8.3 (two), 8.4.5 (three, one replacing the bare ch.~5 citation with p.~41), 5 (one). Queue next:
disp83b.part2 (Turner ch. 5 continued, ch. 6--7 and the problems) and the cohort keyness files for the next --question strings.
## BH. Mensink & Matthias 2021, disp83o.part2 (pp. 285, 289, 310) -- the targeted comb of 10-14 re-selects two read pages and adds one -- CEAR v1.0.23, 2026-10-14, Fable
pp. 285 and 310 are the Heinold (Leipzig) and Toscano (Naples) pages of note BB; the comb re-selected them under its own seeds, which is the
expected behaviour of a seeded graph on a proceedings volume with few dispersion chapters, and no new sentence is owed from them.

p. 289 -- Tinarelli & Trini Castelli, "Assessment of the Sensitivity to the Input Condition Using MicroSpray Lagrangian Particle Model for Puff
Releases in UDINEE Project" (Joint Urban 2003, Oklahoma City). "The uncertainty on the driving input conditions for modeling the dispersion of
pollutants in the atmosphere is a critical issue ... Mostly, only single values of wind speed and direction are available in real scenarios as
information for model simulations. Especially in built environments, observations are inevitably affected by local effects and might not be
fully representative of the actual incoming flow." "The model predicted concentrations are in turn determined by the availability or the
possible choice of the wind field data driving the simulation." Earns (8.3, the wind-audit remark, one sentence): the kernel is driven by one
wind record, KSAV, and the published sensitivity exercise on exactly this question -- two admissible wind inputs for the same puff releases --
finds the output field moving with the input choice, so the Kennedy--O'Hagan inadequacy term delta(u_*, L) of 8.2 has a second argument, the
representativeness of the single anemometer, which the on-site wind at 1002 (61103/61104, 2014--) can test for the receptor nearest it and
nothing can test for the west-side cluster. Bib: cite as a chapter of mensink2021 with p. 289 (the bibitem lists chapters; this one is to be
added to its list).

Reading-programme note. The seeded comb on this volume returns the same three dispersion chapters under every seed set tried (disp83e/h/l/o);
the volume is exhausted for Section 8 and leaves the queue. The 2022 volume (Mensink & Jorba) has terms but no extract yet; it is the next
Mensink comb, with the low-cost-sensor chapters its title promises as the seeds.
## BL. Stull ch. 18 Atmospheric Boundary Layer (met83d.part1: pp. 158, 537, 714, 718, 719, 725, 733) -- the surface-layer pages behind the (u_*, L) indictment -- CEAR v1.0.23, 2026-10-14, Fable
Read from the first-comb extract on main (met83d was listed in U from its head; the chapter-18 pages were never read whole). p. 537 is the
thunderstorm chapter's bulk Richardson number (CAPE over 0.5 dM^2), selected on "richardson number"; it earns nothing for a surface-layer
report and is noted so the comb's "bulk richardson" seed is retired. p. 158 (ch. 5): Ri_c = 0.25, "laminar flow exists only if the layer of
air is stable both dynamically and statically"; earns nothing new.

p. 714 (18.x, mixed-layer growth). dz_i/dt = w_e + w_s; F_H(z_i) = -w_e dtheta; "During free convection ... the entrained kinematic heat flux is
approximately 20% of the surface heat flux ... A = 0.2 is called the Ball ratio"; worked: w_e = 0.02 m/s "when applied over 12 h of daylight
works out to z_i = 864 m". Earns (8.3, one clause beside the mixing-height remark): the mixed-layer depth the kernel's convective hours sit
under is set by the surface heat flux and the capping jump, neither of which KSAV reports, so the daytime z_i that bounds vertical dilution
is an unobserved input in the same class as L -- the hh_mixing_height.py estimate is a flux-ratio reconstruction, not a measurement.

p. 718 (Log profile, neutral). u_* = k M(z_R) / ln(z_R/z_o) (18.13); M(z) = (u_*/k) ln(z/z_o) (18.14a); "A perfectly logarithmic wind profile
would be expected only for neutral static stability (e.g., overcast and windy) over a uniform surface." "The drag coefficient decreases as
the air becomes more statically stable. For unstable air, roughness is less important". Earns (8.3, the roughness sentence): the AERSURFACE
z_o by sector enters the kernel through 18.13, a neutral-profile identity, so u_* is exact only on overcast, windy hours and is biased in the
two regimes the port signal lives in -- stable nights (profile log-linear, 18.15) and convective middays (profile radix, 18.17) -- which is
the mechanism behind the refit's stability-class misfit. One sentence.

p. 719 (Obukhov length; radix layer). L = -u_*^3 / (k (|g|/T_v) F_Hsfc) (18.16): "the height in the stable surface layer below which shear
production of turbulence exceeds buoyant consumption"; worked L = 41.3 m at u_* = 0.3, F_H = -0.05; at z = 50 m the stable profile gives
11.3 m/s against 5.9 neutral -- a factor of 1.9 in wind at 50 m from stability alone. Radix layer: "For statically unstable ABLs with vigorous
convective thermals ... wind speed becomes uniform with height a short distance above the ground" (18.17, zeta_* with w_*). Earns (8.3,
the Turner sentence's neighbour): L is a cube of u_* over a heat flux, so a 25 percent error in u_* is a doubling of L, and the stable-hour
transport wind at plume height differs from the neutral extrapolation by a factor near two in the worked case -- the size of the
stability-class misfit tab:refit records is the size this page predicts. One sentence; the 1.9 is the number.

p. 725 (TKE budget). S = u_*^2 dM/dz ~ a M^3, a = 2e-4 m^-1 at 10 m; B = (|g|/T_v) F_Hsfc; epsilon = TKE^{3/2}/L_eps, L_eps ~ 50 m; R_f = B/S;
"eq. (18.31b) for S is not accurate for statically stable conditions"; worked night TKE 1.14 m^2 s^-2 at M = 5, F_H = -0.02. Earns (8.4.2,
the one-minute panel): sigma_theta^2 and sigma_w^2 are the lateral and vertical shares of a TKE whose shear production goes as M^3 and whose
buoyant term changes sign at sunset, so the day/night ratio of sigma_theta the panel measures (2.7--5.3 within a speed class) is the
signature of B switching sign at fixed S, and a scheme in hourly inputs cannot carry it because B is a flux no hourly station reports. One
sentence.

p. 733 (summary). "At night in fair weather, there is a shallow stable boundary layer near the ground, with a nearly neutral residual layer
above. Turbulence is weak and sporadic. Winds often become calm near the surface, but can be very fast a few hundred meters above ground."
"K-theory, neglects the large eddies, but gives good answers for special regions such as the surface layer in the bottom 10% of the
atmospheric boundary layer." Earns (8.3): the calm-hour predicate (U < 1.5 m/s at KSAV) selects the hours in which the 10 m wind is least
representative of the transport wind above it -- the nocturnal jet case -- so the calm-hour exclusion removes the hours the kernel would most
misread, and the exclusion is a condition of the kernel, not only of the receptors. One clause.

Status in tab:adm: none changes. Owed: 8.3 x3 (roughness/neutral identity; L as cube of u_*, the 1.9; calm-hour predicate), 8.3 mixing-height
clause, 8.4.2 TKE sentence; all cite stull2015 with pages. Queue next: met83h parts (the chapter-vocabulary comb: pp. 125, 433, 665, 713 are
new; 749/750/757 read in BC) once TL's push lands them on main.
## BL. Stull ch. 18 Atmospheric Boundary Layer (met83d.part1: pp. 158, 537, 714, 718, 719, 725, 733) -- the surface-layer pages behind the (u_*, L) indictment -- CEAR v1.0.23, 2026-10-14, Fable
Read from the first-comb extract on main (met83d was listed in U from its head; the chapter-18 pages were never read whole). p. 537 is the
thunderstorm chapter's bulk Richardson number (CAPE over 0.5 dM^2), selected on "richardson number"; it earns nothing for a surface-layer
report and is noted so the comb's "bulk richardson" seed is retired. p. 158 (ch. 5): Ri_c = 0.25, "laminar flow exists only if the layer of
air is stable both dynamically and statically"; earns nothing new.

p. 714 (18.x, mixed-layer growth). dz_i/dt = w_e + w_s; F_H(z_i) = -w_e dtheta; "During free convection ... the entrained kinematic heat flux is
approximately 20% of the surface heat flux ... A = 0.2 is called the Ball ratio"; worked: w_e = 0.02 m/s "when applied over 12 h of daylight
works out to z_i = 864 m". Earns (8.3, one clause beside the mixing-height remark): the mixed-layer depth the kernel's convective hours sit
under is set by the surface heat flux and the capping jump, neither of which KSAV reports, so the daytime z_i that bounds vertical dilution
is an unobserved input in the same class as L -- the hh_mixing_height.py estimate is a flux-ratio reconstruction, not a measurement.

p. 718 (Log profile, neutral). u_* = k M(z_R) / ln(z_R/z_o) (18.13); M(z) = (u_*/k) ln(z/z_o) (18.14a); "A perfectly logarithmic wind profile
would be expected only for neutral static stability (e.g., overcast and windy) over a uniform surface." "The drag coefficient decreases as
the air becomes more statically stable. For unstable air, roughness is less important". Earns (8.3, the roughness sentence): the AERSURFACE
z_o by sector enters the kernel through 18.13, a neutral-profile identity, so u_* is exact only on overcast, windy hours and is biased in the
two regimes the port signal lives in -- stable nights (profile log-linear, 18.15) and convective middays (profile radix, 18.17) -- which is
the mechanism behind the refit's stability-class misfit. One sentence.

p. 719 (Obukhov length; radix layer). L = -u_*^3 / (k (|g|/T_v) F_Hsfc) (18.16): "the height in the stable surface layer below which shear
production of turbulence exceeds buoyant consumption"; worked L = 41.3 m at u_* = 0.3, F_H = -0.05; at z = 50 m the stable profile gives
11.3 m/s against 5.9 neutral -- a factor of 1.9 in wind at 50 m from stability alone. Radix layer: "For statically unstable ABLs with vigorous
convective thermals ... wind speed becomes uniform with height a short distance above the ground" (18.17, zeta_* with w_*). Earns (8.3,
the Turner sentence's neighbour): L is a cube of u_* over a heat flux, so a 25 percent error in u_* is a doubling of L, and the stable-hour
transport wind at plume height differs from the neutral extrapolation by a factor near two in the worked case -- the size of the
stability-class misfit tab:refit records is the size this page predicts. One sentence; the 1.9 is the number.

p. 725 (TKE budget). S = u_*^2 dM/dz ~ a M^3, a = 2e-4 m^-1 at 10 m; B = (|g|/T_v) F_Hsfc; epsilon = TKE^{3/2}/L_eps, L_eps ~ 50 m; R_f = B/S;
"eq. (18.31b) for S is not accurate for statically stable conditions"; worked night TKE 1.14 m^2 s^-2 at M = 5, F_H = -0.02. Earns (8.4.2,
the one-minute panel): sigma_theta^2 and sigma_w^2 are the lateral and vertical shares of a TKE whose shear production goes as M^3 and whose
buoyant term changes sign at sunset, so the day/night ratio of sigma_theta the panel measures (2.7--5.3 within a speed class) is the
signature of B switching sign at fixed S, and a scheme in hourly inputs cannot carry it because B is a flux no hourly station reports. One
sentence.

p. 733 (summary). "At night in fair weather, there is a shallow stable boundary layer near the ground, with a nearly neutral residual layer
above. Turbulence is weak and sporadic. Winds often become calm near the surface, but can be very fast a few hundred meters above ground."
"K-theory, neglects the large eddies, but gives good answers for special regions such as the surface layer in the bottom 10% of the
atmospheric boundary layer." Earns (8.3): the calm-hour predicate (U < 1.5 m/s at KSAV) selects the hours in which the 10 m wind is least
representative of the transport wind above it -- the nocturnal jet case -- so the calm-hour exclusion removes the hours the kernel would most
misread, and the exclusion is a condition of the kernel, not only of the receptors. One clause.

Status in tab:adm: none changes. Owed: 8.3 x3 (roughness/neutral identity; L as cube of u_*, the 1.9; calm-hour predicate), 8.3 mixing-height
clause, 8.4.2 TKE sentence; all cite stull2015 with pages. Queue next: met83h parts (the chapter-vocabulary comb: pp. 125, 433, 665, 713 are
new; 749/750/757 read in BC) once TL's push lands them on main.
## BN. Zimmerman & Ver Hoef (2024), stat85d.part1: pp. 30, 32, 39, 55, 57, 121, 131, 132 -- the model-class pages -- CEAR v1.0.23, 2026-10-14, Fable
p. 30 (1.3). Gauss--Markov: Sigma = sigma^2 I; "A spatial linear model is defined in this book as a linear model for spatial data for which the
elements of Sigma are spatially structured functions of the data sites"; the spatial Aitken model Sigma = sigma^2 R with R "known (i.e.,
completely specified by the modeler)". Earns (7, one clause): the site model with Driscoll--Kraay errors is an Aitken-type correction with R
estimated from the residuals rather than specified, which the book's Chapter 5 treats as the route to GLS "insofar as the estimation of the
mean structure is concerned".
p. 32. Sigma(theta) = sigma^2 exp(-||s_i - s_j||/alpha): "Small values of alpha correspond to weak spatial correlation ... The advantage of
estimating theta is that it allows the data themselves to inform the modeler as to the nature and strength of the spatial covariance ... The
disadvantage is that it considerably complicates inference for beta." Earns nothing new beyond the kernel-form sentence of note R.
p. 55 (2.x). e(S_i) = Z(S_i) + delta(S_i): "Z ... 'noiseless' versions of y_i - x_i' beta ... delta ... measurement errors that are independent
of the Z"; Z itself "the sum of a zero-mean mean-square continuous process ... whose range of correlation exists and exceeds the minimum
distance between data sites, and an independent zero-mean process ... whose range" is below it (micro-scale). Earns (A4 / 8.4, one sentence):
the nugget at a receptor is two things the book keeps apart -- instrument error and sub-receptor-spacing variation -- and the T640/PurpleAir
reconciliation (tab:femrecon) estimates only the first; the second is the within-block variation that one sensor per block cannot see, and it
sits inside delta_s as noise, not inside the kernel as signal.
p. 57 (exercise 12): C(h) = C_Z(0) + sigma_0^2 at h = 0, C_Z(h) for ||h|| > 0; "sigma_0^2 satisfies the definition of the nugget effect".
Earns: the formal line for the A4 sentence above.
p. 121 (5, GLS). "GLS, like OLS, requires the specification, up to a multiplicative constant, of the covariance structure of model errors.
Since the correlation structure generally is unknown, not even GLS is quite suited for the task. However, the likelihood-based estimation
methods ... are essentially equivalent to GLS insofar as the estimation of the mean structure is concerned". Earns (7 / 8.5.1): the
restricted-likelihood route and the DK route estimate the same mean structure; the choice between them is a choice of how R is learned, not
of what beta is -- which is why the Bayesian window contrast (AR(1) integrated) and the DK site model are reconcilable in one sentence.
p. 131 (5.3--5.4). Effective sample size n* = 0.52n and 0.66n in the toy examples: "the effective sample size depends not only on the covariance
structure of the spatial linear model, but also on its mean structure." Spatial mixed model y = X beta + Z b + d, Var(b) = sigma^2 G, Var(d) =
sigma^2 D, R = Z G Z' + D. Earns (8.2 count ceiling, one clause): n_eff = n(1-rho)/(1+rho) of hh_window_bayes is the time-series case of the
book's n*, and the book's warning that n* depends on the mean structure is why the step regressor's n_eff is computed on the two-window
residual, not on the raw series.
p. 132 (5.5, spatial confounding and the red shift). "classical spatial mixed linear model with measurement errors, for which Z = D = I so that
R = G + I and y = X beta + b + d, where b represents an n-vector of site-specific random effects and d represents a measurement error vector."
Earns: the formal object behind the 8.5.1 "unified assignment--dispersion model" sentence (random site effects plus measurement error); the
confounding discussion itself was read at p. 137 (note T) and its ruling stands (design variable -> variance, not bias).
Status in tab:adm: none changes. Owed: A4/8.4 nugget-decomposition sentence (pp. 55, 57), 7/8.5.1 GLS-equivalence clause (p. 121), 8.2 n_eff
clause (p. 131). Queue next: met83h parts (chapter-vocabulary Stull pages) once on main; Mensink & Jorba 2022 terms build.
## BO. Stull, met83h.part1 -- the first pages chosen from chapter 19's own vocabulary (hh_reading_graph v0.5, seeds plume centerline / pollutant dispersion / stable boundary / mixed layer + local 'convective mixed'): pp. 109, 125, 433, 507, 641, 665, 671 -- CEAR v1.0.23, 2026-10-14, Fable
Verdict on the comb first. The local-candidate pass lifted one phrase ("convective mixed", 1.23) and the extractor then ranked pages by the
seeds plus that phrase and the book's pedagogy strings (find, check units, sample application), which it has not learned to discount: four of
the seven pages here are worked examples from other chapters (LCL and wet-bulb, p. 109; moisture flux, p. 125; dryline, p. 433; MCS rear
inflow jet, p. 507; tropical-cyclone Carnot cycle, p. 641). The comb's defect is now precise -- the pedagogy strings are shared by every page
of this book and must go on the boilerplate strip list in hh_reading_terms (as "springer proceedings" did for Mensink) before the
chapter-vocabulary pass can pay. Two pages earn.

p. 665 (17, thermals). W = sqrt( |g| z_i (theta_vp - theta_ve) / (C_w T_ve) ) (17.4), C_w ~ 5: "warmer thermals in deeper boundary layers have
greater updraft speeds"; worked: 1 km mixed layer, 2 K excess -> W = 3.65 m/s; "In convection, these updrafts must have downdrafts between
them, but usually of larger diameter and slower speeds." Earns (8.3, the convective clause of v7.100ag): the w_* regime's vertical velocity is
a few metres per second against a surface wind of two to five, so a ground-level release at midday is lofted through the receptor height
within a hundred metres of the road -- the quantitative form of "works completely differently" (p. 751), and the reason the A--B cells of
tab:pgclass read near zero: the plume is above the receptor before it reaches it. One clause.

p. 671 (17, sea breeze). "A sea-breeze front marks the leading edge of the advancing cool marine air and behaves similarly to a weak advancing
cold front"; the sea-breeze head "roughly twice as thick as the subsequent portion of the feeder cool onshore flow (which is 0.5 to 1 km
thick)"; "As the cool marine air flows over the land, a thermal internal boundary layer (TIBL) forms just above the ground ... grows in depth
z_i with the square ro[ot of distance inland]". Earns (8.3, beside the C12 sea-breeze check and the met-equivalence panel): the receptors sit
inside the TIBL of an onshore flow whose depth grows with the square root of fetch from the river and the coast, so the afternoon mixing
depth at the west-side blocks is a function of wind direction as well as of heat flux -- a second reason the sector regressions carry a
direction-specific dilution that the kernel's single z_i cannot, and the physical content of the sea-breeze predicate C12 already encodes.
One sentence.

Status in tab:adm: none changes. Owed: 8.3 convective clause (p. 665), 8.3 TIBL sentence (p. 671). Tool: hh_reading_terms boilerplate list
gains the Stull pedagogy strings (find, find answer, check units, sample application, answer given, physics ok, units ok, stull practical,
practical meteorology) -- a one-line patch before the next met comb.
## BP. Stull met83h parts 2--3: coastal fetch, encroachment and the limits of the worked examples
CEAR v1.0.23; 2026-10-14. Literature note, not a method-run log.

Retrieval chain: hh_reading_graph v0.5 local candidates -> met83h question string
(plume centerline; pollutant dispersion; stable boundary; mixed layer; convective mixed)
-> text_lit/extracts/Practical_Meteorology_2015_R_Stull_OCR_compact__met83h.part2.txt
and __met83h.part3.txt. Both retrieved from GitHub this turn. Part 2 is truncated
near the end by the connector; part 3 supplies the continuation and the exercise page.
Only the passages actually returned below are treated as read.

Locator convention: bracketed p.713 etc. are the extractor's PDF-page locators.
The Project File contents list instead places Mixed-Layer Temperature at printed
p.697 and Gaussian Concentration Distribution at printed p.734. The observed offset
is 16 pages in these chapters. Do not silently use extraction locators as printed
bibliographic pages. Until rendered pages confirm them, cite chapter/equation.

### 1. Sea-breeze TIBL, continuation following extract p.671
Quote: "Above this height, the air still feels the marine influence, and not the
warmer land." Stull's worked case gives 0.365 km at x=5 km, F_H=0.2 K m s^-1,
M=5 m s^-1 and gamma=3 K km^-1. Equation 17.10:
    z_TIBL(x) = [2 F_H x / (gamma M)]^(1/2).
This is a model conditional on heat flux, incoming stratification, fetch and wind,
not a Savannah measurement. It motivates a fetch-sensitive dilution check; it does
not establish the west-side receptors' TIBL depth. A river shoreline cannot be
substituted for the marine shoreline without a new upstream-history argument.
Integration delivered this turn: one dlw in the C12 derivation, with the equation,
its conditions, and the distinction between an onshore indicator and measured z_i.

### 2. Extract p.713, mixed-layer temperature / encroachment
Quote: "Use the potential temperature profile at the end of the night (early morning)
as the starting sounding for forecasting daytime temperature profiles."
Quote: "This method of finding mixed layer growth is called the encroachment method,
or thermodynamic method, and explains roughly 90% of typical mixed-layer growth on
sunny days with winds less than 10 m s-1."
The required inputs are an initial vertical temperature profile and accumulated
heating. The reported 90% is the textbook's regime-specific characterization, not
an R^2 for Savannah and not validation of hh_mixing_height.py.
Integration: a second C12 dlw distinguishing reconstruction from measurement.

### 3. Extract p.714, entrainment / flux ratio
Quote: "This special ratio works only for heat, and does not apply to other variables."
The ratio is A=0.2 for free-convective entrainment heat flux relative to surface
heat flux. General growth relation: dz_i/dt = w_e + w_s.
Do not transfer A=0.2 to pollutant flux, assume subsidence zero, or infer vertical
mixing from the unchanged coefficient in a binary sea-breeze sensitivity check.
Integration: the second C12 dlw includes entrainment and subsidence explicitly.

### 4. Extract pp.718--719: repeats of BL
The neutral profile and the worked stable profile are returned again; no new result.
The worked 11.3 versus 5.9 m/s comparison is illustrative, not an observed Savannah
bias or a calibration of the kernel's misfit. The logarithmic relation requires
neutral, horizontally suitable conditions; it is not 'exact on overcast hours'.

### 5. Extract pp.749--750 and p.757: repeats of BC / exercises
The 75 m stack and its roughly 292 m equilibrium centerline are a worked example,
not the Savannah mill's effective stack height. The example cannot identify the
actual 1.6 km footprint or exclude a ground-level contribution by itself.
Part 3 returns the remaining footprint example and exercises A11--A22: no new
empirical observation is licensed. No new sentence is owed from these repeats.

### 6. Corrections to earlier literature integration
Stull's worked sigma_v>sigma_w example demonstrates anisotropy consistent with one
stable example; it is not a necessary-and-sufficient stability classifier.
Angular sigma_theta^2 is not velocity variance or a component of TKE. The day/night
sigma_theta contrast does not hold shear production fixed and does not identify
buoyancy production. The patch replaces both earlier dl lines with these limits.

### Delivered integration
patch_v7100an_verified.py adds the two C12 relations and replaces the two misleading
one-minute-wind relations. It also withdraws the FRS exposure lower-bound inference
identified during source checking (documented in METHOD_NOTES BQ).
No manuscript status or causal attribution is promoted by this reading.
## BP. Stull met83h parts 2--3: coastal fetch, encroachment and the limits of the worked examples
CEAR v1.0.23; 2026-10-14. Literature note, not a method-run log.

Retrieval chain: hh_reading_graph v0.5 local candidates -> met83h question string
(plume centerline; pollutant dispersion; stable boundary; mixed layer; convective mixed)
-> text_lit/extracts/Practical_Meteorology_2015_R_Stull_OCR_compact__met83h.part2.txt
and __met83h.part3.txt. Both retrieved from GitHub this turn. Part 2 is truncated
near the end by the connector; part 3 supplies the continuation and the exercise page.
Only the passages actually returned below are treated as read.

Locator convention: bracketed p.713 etc. are the extractor's PDF-page locators.
The Project File contents list instead places Mixed-Layer Temperature at printed
p.697 and Gaussian Concentration Distribution at printed p.734. The observed offset
is 16 pages in these chapters. Do not silently use extraction locators as printed
bibliographic pages. Until rendered pages confirm them, cite chapter/equation.

### 1. Sea-breeze TIBL, continuation following extract p.671
Quote: "Above this height, the air still feels the marine influence, and not the
warmer land." Stull's worked case gives 0.365 km at x=5 km, F_H=0.2 K m s^-1,
M=5 m s^-1 and gamma=3 K km^-1. Equation 17.10:
    z_TIBL(x) = [2 F_H x / (gamma M)]^(1/2).
This is a model conditional on heat flux, incoming stratification, fetch and wind,
not a Savannah measurement. It motivates a fetch-sensitive dilution check; it does
not establish the west-side receptors' TIBL depth. A river shoreline cannot be
substituted for the marine shoreline without a new upstream-history argument.
Integration delivered this turn: one dlw in the C12 derivation, with the equation,
its conditions, and the distinction between an onshore indicator and measured z_i.

### 2. Extract p.713, mixed-layer temperature / encroachment
Quote: "Use the potential temperature profile at the end of the night (early morning)
as the starting sounding for forecasting daytime temperature profiles."
Quote: "This method of finding mixed layer growth is called the encroachment method,
or thermodynamic method, and explains roughly 90% of typical mixed-layer growth on
sunny days with winds less than 10 m s-1."
The required inputs are an initial vertical temperature profile and accumulated
heating. The reported 90% is the textbook's regime-specific characterization, not
an R^2 for Savannah and not validation of hh_mixing_height.py.
Integration: a second C12 dlw distinguishing reconstruction from measurement.

### 3. Extract p.714, entrainment / flux ratio
Quote: "This special ratio works only for heat, and does not apply to other variables."
The ratio is A=0.2 for free-convective entrainment heat flux relative to surface
heat flux. General growth relation: dz_i/dt = w_e + w_s.
Do not transfer A=0.2 to pollutant flux, assume subsidence zero, or infer vertical
mixing from the unchanged coefficient in a binary sea-breeze sensitivity check.
Integration: the second C12 dlw includes entrainment and subsidence explicitly.

### 4. Extract pp.718--719: repeats of BL
The neutral profile and the worked stable profile are returned again; no new result.
The worked 11.3 versus 5.9 m/s comparison is illustrative, not an observed Savannah
bias or a calibration of the kernel's misfit. The logarithmic relation requires
neutral, horizontally suitable conditions; it is not 'exact on overcast hours'.

### 5. Extract pp.749--750 and p.757: repeats of BC / exercises
The 75 m stack and its roughly 292 m equilibrium centerline are a worked example,
not the Savannah mill's effective stack height. The example cannot identify the
actual 1.6 km footprint or exclude a ground-level contribution by itself.
Part 3 returns the remaining footprint example and exercises A11--A22: no new
empirical observation is licensed. No new sentence is owed from these repeats.

### 6. Corrections to earlier literature integration
Stull's worked sigma_v>sigma_w example demonstrates anisotropy consistent with one
stable example; it is not a necessary-and-sufficient stability classifier.
Angular sigma_theta^2 is not velocity variance or a component of TKE. The day/night
sigma_theta contrast does not hold shear production fixed and does not identify
buoyancy production. The patch replaces both earlier dl lines with these limits.

### Delivered integration
patch_v7100an_verified.py adds the two C12 relations and replaces the two misleading
one-minute-wind relations. It also withdraws the FRS exposure lower-bound inference
identified during source checking (documented in METHOD_NOTES BQ).
No manuscript status or causal attribution is promoted by this reading.
## BP. Stull met83h parts 2--3: coastal fetch, encroachment and the limits of the worked examples
CEAR v1.0.23; 2026-10-14. Literature note, not a method-run log.

Retrieval chain: hh_reading_graph v0.5 local candidates -> met83h question string
(plume centerline; pollutant dispersion; stable boundary; mixed layer; convective mixed)
-> text_lit/extracts/Practical_Meteorology_2015_R_Stull_OCR_compact__met83h.part2.txt
and __met83h.part3.txt. Both retrieved from GitHub this turn. Part 2 is truncated
near the end by the connector; part 3 supplies the continuation and the exercise page.
Only the passages actually returned below are treated as read.

Locator convention: bracketed p.713 etc. are the extractor's PDF-page locators.
The Project File contents list instead places Mixed-Layer Temperature at printed
p.697 and Gaussian Concentration Distribution at printed p.734. The observed offset
is 16 pages in these chapters. Do not silently use extraction locators as printed
bibliographic pages. Until rendered pages confirm them, cite chapter/equation.

### 1. Sea-breeze TIBL, continuation following extract p.671
Quote: "Above this height, the air still feels the marine influence, and not the
warmer land." Stull's worked case gives 0.365 km at x=5 km, F_H=0.2 K m s^-1,
M=5 m s^-1 and gamma=3 K km^-1. Equation 17.10:
    z_TIBL(x) = [2 F_H x / (gamma M)]^(1/2).
This is a model conditional on heat flux, incoming stratification, fetch and wind,
not a Savannah measurement. It motivates a fetch-sensitive dilution check; it does
not establish the west-side receptors' TIBL depth. A river shoreline cannot be
substituted for the marine shoreline without a new upstream-history argument.
Integration delivered this turn: one dlw in the C12 derivation, with the equation,
its conditions, and the distinction between an onshore indicator and measured z_i.

### 2. Extract p.713, mixed-layer temperature / encroachment
Quote: "Use the potential temperature profile at the end of the night (early morning)
as the starting sounding for forecasting daytime temperature profiles."
Quote: "This method of finding mixed layer growth is called the encroachment method,
or thermodynamic method, and explains roughly 90% of typical mixed-layer growth on
sunny days with winds less than 10 m s-1."
The required inputs are an initial vertical temperature profile and accumulated
heating. The reported 90% is the textbook's regime-specific characterization, not
an R^2 for Savannah and not validation of hh_mixing_height.py.
Integration: a second C12 dlw distinguishing reconstruction from measurement.

### 3. Extract p.714, entrainment / flux ratio
Quote: "This special ratio works only for heat, and does not apply to other variables."
The ratio is A=0.2 for free-convective entrainment heat flux relative to surface
heat flux. General growth relation: dz_i/dt = w_e + w_s.
Do not transfer A=0.2 to pollutant flux, assume subsidence zero, or infer vertical
mixing from the unchanged coefficient in a binary sea-breeze sensitivity check.
Integration: the second C12 dlw includes entrainment and subsidence explicitly.

### 4. Extract pp.718--719: repeats of BL
The neutral profile and the worked stable profile are returned again; no new result.
The worked 11.3 versus 5.9 m/s comparison is illustrative, not an observed Savannah
bias or a calibration of the kernel's misfit. The logarithmic relation requires
neutral, horizontally suitable conditions; it is not 'exact on overcast hours'.

### 5. Extract pp.749--750 and p.757: repeats of BC / exercises
The 75 m stack and its roughly 292 m equilibrium centerline are a worked example,
not the Savannah mill's effective stack height. The example cannot identify the
actual 1.6 km footprint or exclude a ground-level contribution by itself.
Part 3 returns the remaining footprint example and exercises A11--A22: no new
empirical observation is licensed. No new sentence is owed from these repeats.

### 6. Corrections to earlier literature integration
Stull's worked sigma_v>sigma_w example demonstrates anisotropy consistent with one
stable example; it is not a necessary-and-sufficient stability classifier.
Angular sigma_theta^2 is not velocity variance or a component of TKE. The day/night
sigma_theta contrast does not hold shear production fixed and does not identify
buoyancy production. The patch replaces both earlier dl lines with these limits.

### Delivered integration
patch_v7100an_verified.py adds the two C12 relations and replaces the two misleading
one-minute-wind relations. It also withdraws the FRS exposure lower-bound inference
identified during source checking (documented in METHOD_NOTES BQ).
No manuscript status or causal attribution is promoted by this reading.
## BP. Stull met83h parts 2--3: coastal fetch, encroachment and the limits of the worked examples
CEAR v1.0.23; 2026-10-14. Literature note, not a method-run log.

Retrieval chain: hh_reading_graph v0.5 local candidates -> met83h question string
(plume centerline; pollutant dispersion; stable boundary; mixed layer; convective mixed)
-> text_lit/extracts/Practical_Meteorology_2015_R_Stull_OCR_compact__met83h.part2.txt
and __met83h.part3.txt. Both retrieved from GitHub this turn. Part 2 is truncated
near the end by the connector; part 3 supplies the continuation and the exercise page.
Only the passages actually returned below are treated as read.

Locator convention: bracketed p.713 etc. are the extractor's PDF-page locators.
The Project File contents list instead places Mixed-Layer Temperature at printed
p.697 and Gaussian Concentration Distribution at printed p.734. The observed offset
is 16 pages in these chapters. Do not silently use extraction locators as printed
bibliographic pages. Until rendered pages confirm them, cite chapter/equation.

### 1. Sea-breeze TIBL, continuation following extract p.671
Quote: "Above this height, the air still feels the marine influence, and not the
warmer land." Stull's worked case gives 0.365 km at x=5 km, F_H=0.2 K m s^-1,
M=5 m s^-1 and gamma=3 K km^-1. Equation 17.10:
    z_TIBL(x) = [2 F_H x / (gamma M)]^(1/2).
This is a model conditional on heat flux, incoming stratification, fetch and wind,
not a Savannah measurement. It motivates a fetch-sensitive dilution check; it does
not establish the west-side receptors' TIBL depth. A river shoreline cannot be
substituted for the marine shoreline without a new upstream-history argument.
Integration delivered this turn: one dlw in the C12 derivation, with the equation,
its conditions, and the distinction between an onshore indicator and measured z_i.

### 2. Extract p.713, mixed-layer temperature / encroachment
Quote: "Use the potential temperature profile at the end of the night (early morning)
as the starting sounding for forecasting daytime temperature profiles."
Quote: "This method of finding mixed layer growth is called the encroachment method,
or thermodynamic method, and explains roughly 90% of typical mixed-layer growth on
sunny days with winds less than 10 m s-1."
The required inputs are an initial vertical temperature profile and accumulated
heating. The reported 90% is the textbook's regime-specific characterization, not
an R^2 for Savannah and not validation of hh_mixing_height.py.
Integration: a second C12 dlw distinguishing reconstruction from measurement.

### 3. Extract p.714, entrainment / flux ratio
Quote: "This special ratio works only for heat, and does not apply to other variables."
The ratio is A=0.2 for free-convective entrainment heat flux relative to surface
heat flux. General growth relation: dz_i/dt = w_e + w_s.
Do not transfer A=0.2 to pollutant flux, assume subsidence zero, or infer vertical
mixing from the unchanged coefficient in a binary sea-breeze sensitivity check.
Integration: the second C12 dlw includes entrainment and subsidence explicitly.

### 4. Extract pp.718--719: repeats of BL
The neutral profile and the worked stable profile are returned again; no new result.
The worked 11.3 versus 5.9 m/s comparison is illustrative, not an observed Savannah
bias or a calibration of the kernel's misfit. The logarithmic relation requires
neutral, horizontally suitable conditions; it is not 'exact on overcast hours'.

### 5. Extract pp.749--750 and p.757: repeats of BC / exercises
The 75 m stack and its roughly 292 m equilibrium centerline are a worked example,
not the Savannah mill's effective stack height. The example cannot identify the
actual 1.6 km footprint or exclude a ground-level contribution by itself.
Part 3 returns the remaining footprint example and exercises A11--A22: no new
empirical observation is licensed. No new sentence is owed from these repeats.

### 6. Corrections to earlier literature integration
Stull's worked sigma_v>sigma_w example demonstrates anisotropy consistent with one
stable example; it is not a necessary-and-sufficient stability classifier.
Angular sigma_theta^2 is not velocity variance or a component of TKE. The day/night
sigma_theta contrast does not hold shear production fixed and does not identify
buoyancy production. The patch replaces both earlier dl lines with these limits.

### Delivered integration
patch_v7100an_verified.py adds the two C12 relations and replaces the two misleading
one-minute-wind relations. It also withdraws the FRS exposure lower-bound inference
identified during source checking (documented in METHOD_NOTES BQ).
No manuscript status or causal attribution is promoted by this reading.
## BP. Stull met83h parts 2--3: coastal fetch, encroachment and the limits of the worked examples
CEAR v1.0.23; 2026-10-14. Literature note, not a method-run log.

Retrieval chain: hh_reading_graph v0.5 local candidates -> met83h question string
(plume centerline; pollutant dispersion; stable boundary; mixed layer; convective mixed)
-> text_lit/extracts/Practical_Meteorology_2015_R_Stull_OCR_compact__met83h.part2.txt
and __met83h.part3.txt. Both retrieved from GitHub this turn. Part 2 is truncated
near the end by the connector; part 3 supplies the continuation and the exercise page.
Only the passages actually returned below are treated as read.

Locator convention: bracketed p.713 etc. are the extractor's PDF-page locators.
The Project File contents list instead places Mixed-Layer Temperature at printed
p.697 and Gaussian Concentration Distribution at printed p.734. The observed offset
is 16 pages in these chapters. Do not silently use extraction locators as printed
bibliographic pages. Until rendered pages confirm them, cite chapter/equation.

### 1. Sea-breeze TIBL, continuation following extract p.671
Quote: "Above this height, the air still feels the marine influence, and not the
warmer land." Stull's worked case gives 0.365 km at x=5 km, F_H=0.2 K m s^-1,
M=5 m s^-1 and gamma=3 K km^-1. Equation 17.10:
    z_TIBL(x) = [2 F_H x / (gamma M)]^(1/2).
This is a model conditional on heat flux, incoming stratification, fetch and wind,
not a Savannah measurement. It motivates a fetch-sensitive dilution check; it does
not establish the west-side receptors' TIBL depth. A river shoreline cannot be
substituted for the marine shoreline without a new upstream-history argument.
Integration delivered this turn: one dlw in the C12 derivation, with the equation,
its conditions, and the distinction between an onshore indicator and measured z_i.

### 2. Extract p.713, mixed-layer temperature / encroachment
Quote: "Use the potential temperature profile at the end of the night (early morning)
as the starting sounding for forecasting daytime temperature profiles."
Quote: "This method of finding mixed layer growth is called the encroachment method,
or thermodynamic method, and explains roughly 90% of typical mixed-layer growth on
sunny days with winds less than 10 m s-1."
The required inputs are an initial vertical temperature profile and accumulated
heating. The reported 90% is the textbook's regime-specific characterization, not
an R^2 for Savannah and not validation of hh_mixing_height.py.
Integration: a second C12 dlw distinguishing reconstruction from measurement.

### 3. Extract p.714, entrainment / flux ratio
Quote: "This special ratio works only for heat, and does not apply to other variables."
The ratio is A=0.2 for free-convective entrainment heat flux relative to surface
heat flux. General growth relation: dz_i/dt = w_e + w_s.
Do not transfer A=0.2 to pollutant flux, assume subsidence zero, or infer vertical
mixing from the unchanged coefficient in a binary sea-breeze sensitivity check.
Integration: the second C12 dlw includes entrainment and subsidence explicitly.

### 4. Extract pp.718--719: repeats of BL
The neutral profile and the worked stable profile are returned again; no new result.
The worked 11.3 versus 5.9 m/s comparison is illustrative, not an observed Savannah
bias or a calibration of the kernel's misfit. The logarithmic relation requires
neutral, horizontally suitable conditions; it is not 'exact on overcast hours'.

### 5. Extract pp.749--750 and p.757: repeats of BC / exercises
The 75 m stack and its roughly 292 m equilibrium centerline are a worked example,
not the Savannah mill's effective stack height. The example cannot identify the
actual 1.6 km footprint or exclude a ground-level contribution by itself.
Part 3 returns the remaining footprint example and exercises A11--A22: no new
empirical observation is licensed. No new sentence is owed from these repeats.

### 6. Corrections to earlier literature integration
Stull's worked sigma_v>sigma_w example demonstrates anisotropy consistent with one
stable example; it is not a necessary-and-sufficient stability classifier.
Angular sigma_theta^2 is not velocity variance or a component of TKE. The day/night
sigma_theta contrast does not hold shear production fixed and does not identify
buoyancy production. The patch replaces both earlier dl lines with these limits.

### Delivered integration
patch_v7100an_verified.py adds the two C12 relations and replaces the two misleading
one-minute-wind relations. It also withdraws the FRS exposure lower-bound inference
identified during source checking (documented in METHOD_NOTES BQ).
No manuscript status or causal attribution is promoted by this reading.
## BW. Mensink & Jorba (eds.) 2022, sens83a (low-cost-sensor seeds) -- the comb's result and part 2 read: pp. 202, 240, 291, 326, 345 -- CEAR v1.0.24, 2026-10-15, Fable
Comb verdict first. The extract index shows what the strip list does not yet cover: Springer's chapter front matter (`author exclusive',
`nature switzerland', `exclusive license', `proceedings complexity', `envelope symbol', `e-mail') scored on eleven of fourteen pages, and the
MathML read-aloud layer (`upper', `left parenthesis', `plus', `alpha') chose pp. 135, 291 and 345 on its own -- the Puri defect of
inventory note v0.1.2, now in a Springer volume. Nine rows go to strip_v1.csv scoped to this slug; the comb reruns under them next turn. Of
the fourteen pages, 196 and 202 are the two the seeds were for (low-cost sensor, data fusion, calibration, machine learning); 196 is in
part 1 and not yet read.
p. 202 (Lenartz, Joassin, Dury, Crespin, ISSeP Liege, "An Evaluation of Data-Driven Models"). "If a sufficiently large number of live
measurements are provided, e.g. via the portals of monitoring stations or low-cost sensors systems ... a geostatistical interpolation could
be performed, yielding to air pollution forecast maps similar to the ones from much more complex modelling systems"; and the standing
caveat of statistical models since the 1970s (Zhang et al. 2012): "their inability to predict unknown situations and to provide a better
understanding of chemical and physical processes". Earns one sentence (8.4, beside the Google fusion-field remark under A3): a fused field
built by interpolation over sensors is a forecast-grade product whose authors concede it cannot predict an unknown situation -- a route
opening is one -- so the fusion field is a check on the regional level (A3) and not an instrument for the post-opening contrast, which is
how 8.4 already uses it; the sentence gives that use its literature standing (lenartz2022, chapter 25 of mensink2022; DOI 10.1007/978-3-031-12786-1_25).
p. 345 (Piccoli et al., Milan lockdown): uncertainty in modelled NO2 assessed by regressing ln(OBS) on ln(MOD) at 38 monitors with slope 1
and intercept 0 imposed, grouped by station type; HRAPIE RR 1.0180 [1.0115-1.0245] per 10 ug/m3 NO2 for avoided hospital admissions.
Earns one clause (8.6 or the health row of tab:remedy): the exposure-response step the residents' case would need is a published RR with
its interval, and it attaches to NO2, which this study has only from TEMPO -- so the health conversion is a TEMPO-side computation, not a
PurpleAir one. Owed, low priority.
p. 326 (Ramacher et al., three European cities): "neglecting the mobility of populations in exposure estimates is known to introduce
substantial BIAS, especially on urban-scales" -- noted for 8.6's population term (the residents are at home at night, on the roads by day);
no sentence until the ACS day/night population split exists. pp. 240 (WMO dust centre) and 291 (BVOC emissions, MathML page) earn nothing.
tab:adm: none changes. Owed: p. 202 sentence (8.4, A3 remark anchor), p. 345 clause (8.6). Queue: p. 196 from part 1; rerun sens83a under the
scoped strip rows; then Li, Hoi, Mok, Yuen 2023 (Air Quality Monitoring and Advanced Bayesian Modelling), the one Bayesian sensor text on the shelf, unread.
## BY. Turner 1970, disp83b.part2 -- pp. 44, 45, 49, 53, 57, 62, 63 (Special Topics, Example Problems, symbols) -- CEAR v1.0.24, 2026-10-15, Fable
OCR is rough (the Workbook is a scan); quotations corrected where unambiguous. Four pages earn.
p. 44 (meteorological conditions of maximum ground-level concentration). "1. For ground-level sources maximum concentrations occur with
stable conditions." "4. For elevated sources maximum concentrations for time periods of about half an hour can occur with fumigation
conditions when an unstable layer increases vertically to mix downward a plume previously discharged within a stable layer ... For large
delta-H, the fumigation will occur some distance from the stack (perhaps 30 to 40 km)." "5. Under stable conditions the maximum
concentrations at ground-level from elevated sources are less than those occurring under unstable conditions and occur at greater
distances ... the difference ... is only a factor of 2 for effective heights of 25 meters and a factor of 5 for H of 75 m." Earns two.
(8.3) The two sources this report separates have opposite stability signatures by the oldest rule in the regulatory lineage: a road is a
ground-level source and peaks in E-G, a stack peaks in A-B and in fumigation -- which is exactly the sign pattern of tab:pgclass at og/wv
(E-G largest) against the midday maximum of the 1002 SO2 exceedances; the stability axis is therefore a source-type discriminant, not only
a dilution axis. (8.4.5) The factor-of-2-to-5 statement bounds how much a 75 m kraft stack's ground maximum can differ between stable and
unstable hours -- a day/night SO2 ratio larger than 5 at 1002 is not dispersion and must be emission or wet removal, which is the premise
the storm test (hh_so2_storm_test.py, METHOD_NOTES BZ) is built on. Two sentences owed.
p. 44-45 (receptor-oriented coordinates; line sources). Gifford 1959: concentration at the receptor from a source at (x, y, H) with the
x-axis upwind equals the source-oriented value -- the licence for summing several sources at one receptor, which tab:bridge does across
I-516 and Louisville. Eq. 5.18 for an infinite line source with the wind normal to it: sigma_y does not appear "since it is assumed that
lateral dispersion from one segment of the line is compensated by dispersion in the opposite direction from adjacent segments", and eq.
5.19 for oblique wind "should not be used where phi is less than 45 deg". Earns one (8.3, beside the Schulte p. 87 parallel-wind bound):
the 1970 rule refuses the line-source form inside 45 deg of parallel; the 2018 kernel bounds its error at under 25% as the angle goes to
90 deg; the I-516 bearing from the west-side receptors sits in the band the older rule excluded and the newer one regularises, so the
kernel's parallel-wind treatment is the one place where the lineage disagrees with itself. Owed.
p. 49 (Problem 1, Table 3-1 note). "Overcast conditions with a wind speed of 7 m/sec indicate that stability class D is most applicable" --
the Turner scheme's own definition of neutral is overcast-and-windy, the same words Stull p. 718 uses for where u_* = kM/ln(z/z_o) holds
(READING_NOTES BL); the neutral slice of hh_bridge_neutral is therefore the Turner class whose definition and the identity's domain coincide.
One clause for the 8.3 neutral sentence; owed.
p. 57 (Problem 23, the expressway). 8,000 vehicles/h at 40 mph -> 1.25 x 10^-1 vehicles per metre; q = vehicles/m x g/s per vehicle;
class D at 300 m, sigma_z = 12 m; eq. 5.18. This is the arithmetic of X_{s,t} in its 1970 form -- emission per metre is flow divided by
speed -- which is why hh_speed_window.py's 37 mph on Louisville enters the dose: at fixed flow a slower street holds more vehicles per
metre. One clause (8.2 or tab:bridge caption); owed. Problem 22's area-source virtual distance (sigma_y0 = s/4.3) is noted as the form a
terminal-yard source would take if GPA ever supplies yard activity; no sentence.
pp. 53, 62, 63 (fumigation problem 13; symbols) earn nothing new. tab:adm: none changes. Queue: Li, Hoi, Mok, Yuen 2023 (Bayesian sensor
text) once its terms file and extract exist; p. 196 of Mensink-Jorba (the parallel BW queue).
## CC. Mensink & Jorba 2022, sens83a.part1 -- pp. 71, 92, 116, 133, 135, 144, 163, 188, 196 -- CEAR v1.0.24, 2026-10-15, Fable
The comb's seeds (low-cost sensor, data fusion, calibration, machine learning) chose chapter openings, and eight of nine pages are abstracts;
the strip rows BW scoped to this slug (author exclusive, nature switzerland, envelope symbol, e-mail, the MathML read-aloud tokens) are the
reason, and the rerun under them is in the block. Two pages earn.
p. 196 (Kassandros, Bagkis, Karatzas, Thessaloniki, "Data Fusion for the Improvement of Low-Cost Air Quality Sensors"): 33 nodes with
Plantower PMS5003 particle sensors -- the PurpleAir's own sensor -- and Alphasense gas cells; the aim is "a calibration procedure through
Machine Learning to upgrade the low-cost air quality sensor performance and investigate the generalization of this function over a specific
area", and the opening premise is that the official stations and the models "still leave open space for improving local AQ knowledge."
Earns one sentence (8.4, the PurpleAir correction paragraph beside the EPA national correction): the sensor under the Harambee House
network is the PMS5003, the same unit a European network calibrates by a learned function whose transfer across an area is the open
question the chapter poses -- which is the question the LA collocation answers for og (r 0.81-0.90, a common negative bias) and leaves open
for hh and wv, so the correction's stationarity (A4) is a sensor-model property, not only a site property. kassandros2022, chapter 24 of
mensink2022, DOI 10.1007/978-3-031-12786-1_24. Owed.
p. 71 (Johansson et al., FMI, HOPE-Enfuser, Helsinki): an operative Gaussian puff-and-plume model that "uses data fusion to adjust the
modelling and learn from the measurement evidence" from "stations and sensors" of "variable quality", with "a novel near-real-time
approach for the dynamic modelling of shipping emissions". Earns one clause (8.5, the unified assignment-dispersion derivation): the form
this report's kernel plus receptors would take as an operative system exists, Gaussian lineage included, with ship emissions as a live
input -- the GPA gate series is the analogue of the AIS feed it runs on. johansson2022, chapter 6. Owed, low priority.
p. 116 (Khan, Ellermann, Hertel, Copenhagen hot-spot): random forest on hourly street-scale NO2 and PM2.5 gives R^2 0.73-0.81 WITHOUT traffic
attributes, which "future work will include" -- noted as the ceiling a learned model reaches from meteorology alone, the reason the
hh_diurnal_align betas are read against a meteorology-matched null and not against zero. No sentence. pp. 92 (RIAT+, Po Valley), 133/135
(hemispheric CMAQ; p. 135 is MathML noise), 144 (birch pollen), 163 (Californian fire PM in Sweden), 188 (CALIOPE) earn nothing for this study.
tab:adm: none changes. Owed from this volume now: p. 202 (BW), p. 196, p. 71.
## CE. Li, Hoi, Mok & Yuen 2023, Air Quality Monitoring and Advanced Bayesian Modelling, bay84a.part1 -- pp. 15, 103, 136, 166, 170, 182, 188, 202 -- CEAR v1.0.24, 2026-10-15, Fable
Comb verdict: the seeds (bayesian, posterior, hierarchical, gaussian process, calibration, low-cost sensor, kalman) plus the book's own three
(model parameters, parameter vector, covariance matrix) chose three reference-list pages (103, 166, 170 -- the back-matter filter passes a
chapter's end-notes when they are not headed `References'); v0.4.5's filter needs a `>30% lines ending in a year-and-journal' rule for
Elsevier chapter bibliographies. Four pages earn, two of them the exact statement of a model this report already runs.
p. 15 (ch. 1, the book's programme): the three problems the Bayesian treatment is for are input selection, model DRIFT ("the drift in the
model coefficients during operational forecasting can introduce forecast error ... different adaptive seasonal models or transitional model
across the seasons"), and model averaging ("the adaptive Bayesian model averaging will be used to produce a weighted forecast from different
model candidates ... according to the importance of their predictions"). Earns one sentence (7.5 or 8.5, beside the DLM): the daily
local-level model of tab:dlm is the adaptive-coefficient device this literature prescribes for drift, and the two-year placebo grid is the
seasonal-model question posed as a date -- so the book's three devices map onto C10 (averaging over error models), the DLM (drift) and C9
(the leave-one-month-out as crude input selection). Owed.
p. 136 (ch. 3, low-cost sensor correction): the PM response of OPC-type sensors is "linear ... up to 40 ug/m3, but an exponential one for a
full range up to 70"; a quadratic was found for the same model elsewhere; a Neph-type sensor is linear below 50 and saturates at 800; RF,
SVR, FFNN and Gaussian processes are the correction families; and "the transfer learning can mitigate the issue of site-specific models by
doing the learning from data at multiple sites". Earns one sentence (8.4, PurpleAir correction, beside the Kassandros p. 196 sentence of
CC): the EPA national correction is linear in raw PM and RH, and the record it is applied to sits almost entirely below the 40 ug/m3 knee
this literature places on the OPC response, so the linearity assumption of A4 holds by range rather than by sensor -- a smoke day is the
one case that crosses the knee, which is a second reason the smoke mask exists. Assumption register gains a row (PurpleAir correction:
linear in raw; verified by range, not by refit). Owed.
p. 182 (ch. 4, 4.1.3): with the design matrix near-singular "the matrix (B^T B)^-1 may be close to singular and the computed inverse will be
inaccurate ... their standard errors become large"; ridge is the remedy, and "as gamma increases in the ridge trace, the estimated coefficients
are constrained by the Gaussian prior distribution and shrink toward zero" (p. 188, with a worked AR(2) in which a third input 0.2 x1 + 0.3
x2 flips the signs of the first two). Earns one sentence (7, the collinearity line of the bridge: `terminal and I-516 lie on one bearing'):
the bearing collinearity of 8.3 is this book's near-singular B^T B, and its prescription -- a Gaussian prior on the coefficient vector,
read off a ridge trace -- is the formal statement of why the connector-side and I-516 doses cannot be separately estimated from the
present inputs and must be bounded (Bound I/II) rather than fitted. Owed.
p. 188 also: the posterior contour check -- "about 47% of the dots is bounded within the 50% contour and 98% within the 99% contour. Hence
the contours are reliable" -- is the calibration test tab:pool's intervals have not had; one line for the assumption register (posterior
interval calibration by simulation, not done), the next check after the three PARTIAL rows. p. 202 (MLP overview) and the three
reference pages earn nothing. tab:adm: none changes. Part 2 (pp. 2xx: the Kalman and adaptive-BMA chapters the seeds were for) is next.
## CG. Li, Hoi, Mok & Yuen 2023, bay84a.part2 -- pp. 214, 263, 264, 269, 293, 309 (ch. 5, the Kalman-filter adaptive model and dynamic Bayesian model averaging) -- CEAR v1.0.24, 2026-10-15, Fable
Three pages earn, and the third names this study's own sensor.
pp. 263-264 (5.3, the adaptive model). "An adaptive linear regression-based air quality model (also known as dynamic linear model in other
applications) has the following form: z_k = beta_{0,k} + beta_{1,k} x_{1,k} + ... + n_k" with "time-varying model coefficients" estimated by
"the standard Kalman filter algorithm", the parameter vector following "beta_{k+1} = beta_k + F_k"; the motive is that a nonadaptive model's
coefficients "are fixed" and drift. Earns one sentence (7.5, beside the DLM of tab:dlm and the Student-t refit): the local-level model this
report fits to the daily delta_d is the m = 0 case of the book's adaptive regression -- the intercept alone drifts -- and the q^{1/2} at the
grid floor (tab:tdlmexact) is the Kalman perturbation variance Q estimated at zero, which in this literature's own terms is the statement
that the coefficient did not drift across tau; the book's remedy for a poorly chosen Q, Bayesian selection of Q and sigma^2 (5.3.3), is M4's
marginal-likelihood selection by another name. Owed.
p. 269 (initialisation and Q). "Apart from using a noninformative Gaussian prior, users can opt to use the estimated parameter vector and
the covariance matrix of the nonadaptive linear regression model for constructing the initial Gaussian distribution"; "large measurement noise
variance corresponds to smaller Kalman gain". Earns one clause for the assumption register: the DLM's week-1 state (hh has none) is the
book's initial Gaussian, and the honest initialisation for og and wv is the pre-period OLS vector and covariance, which is what
hh_dlm_t_exact's Frisch-Waugh-Lovell routine supplies; no sentence beyond the register.
p. 293 (5.5, dynamic Bayesian model averaging, applied to "the low-cost sensor (Purple Air)"). The evidence of each candidate at each step is
the likelihood times "the Ockham factor which penalties more to the model with less robustness", Table 5.4 gives the eleven-step recursion,
and 5.5.3 models "measured PM2.5 concentration of the low-cost sensor (Purple Air)" because the regulatory network "is sparse" and each station
"only represent[s] the air quality over its neighboring region". Earns one sentence (8.4 or 8.5): the one published Bayesian treatment of the
PurpleAir record on the shelf is an adaptive model averaged over candidates with an Ockham penalty -- the device C10 applies across error
models and M4 applies across likelihoods -- and its motive, a sparse regulatory network whose stations represent their own neighbourhoods,
is 8.4.1's three-sites-to-one history read from the sensor side. lihoimokyuen2023, ch. 5. Owed. p. 214 (SVR table: Fabregat et al. 2021
model Barcelona port and cruise traffic from hourly vessel counts) is noted for 8.2.2 -- the vessel-call series is a regression input in that
literature, not a null -- no sentence. p. 309 is a reference page. tab:adm: none changes. Register rows added: DLM initialisation (week-1 state
= nonadaptive OLS prior), Q selection = M4. Queue: the ch. 5 input-selection pages (5.2) and ch. 6 if the comb reaches them under seeds
`evidence; Ockham; model class; transitional model'.
## CJ. Zimmerman & Ver Hoef 2024, stat85b parts 1-2 -- pp. 32, 39, 55, 57, 79, 137, 155-157, 166, 207, 216, 238, 399 (covariance structures, ESDA, GLS and confounding, isotropic models, likelihood) -- CEAR v1.0.24, 2026-10-15, Fable
Reading one of two this turn. Four pages earn, and two of them close assumption-register rows.
p. 79 (3.6.3, additional structure in the dependence). "A graphical diagnostic for assessing separability of the covariance function may be
constructed from the sample acf ... Under separability, we should expect the sample acf {C(h_u, h_v)} to be approximately proportional to
{C(h_u, 0) C(0, h_v)}, and consequently that the matrix whose (k, k')th element is C(h_u_k, h_v_k') should be well-approximated by a rank-one
matrix. A scree plot of the eigenvalues ... A large drop from the first to the second eigenvalue ... supports a separability assumption." Also:
"At least three directions are needed to distinguish isotropy from geometric anisotropy, and four or more" for non-geometric. Earns one
sentence (5, the tab:sep Reading; in v7.100ax) and one tool: tab:sep tests separability by the ratio rho_s(u) at three lags; the book's
scree test is the model-free complement and is the next version of hh_count_septest (register row `separability: ratio test -> add scree').
For the receptor anomalies the space axis has four sites, so the matrix is 4 x K and its second eigenvalue is the statistic.
p. 137 (5, spatial confounding). Restricted spatial regression and its Hughes-Haran variant "yield inferior inferences and we strongly
discourage using them. Instead, we recommend sticking with the GLS-based analysis ... For those data analysts who are extremely concerned
that spatial confounding has adversely affected their GLS-based analysis, we suggest that they either revert to an OLS-based analysis, or
use the OLS estimator but properly account for spatial correlation in the estimation of its variance." And on bias: it "only arises if the
regression variables are regarded as random variables and are correlated with the spatial random effects". Earns one sentence (7, beside
the CR1/DK3 line): the estimator of eq:site is exactly the book's fallback -- OLS with a dependence-aware variance (day clusters, Driscoll-
Kraay) -- and its remaining hazard is not confounding bias but under-coverage, which C11's wild-cluster bootstrap measured at 0.04. Owed.
pp. 55, 155 (measurement error as nugget). The residual "may be decomposed into two or more additive components ... Z(s) ... and delta(s) ...
measurement errors"; the nugget is "the jump in C(r) at the origin" and a covariance with nugget "could result from homoscedastic, spatially
uncorrelated measurement errors". Earns one clause (5 or 8.4): the PurpleAir A/B channel disagreement (the B/A ratios of the health remark)
is the direct estimate of the nugget this book defines, so the west-side cluster's within-cluster correlation (0.88 og-wv) is a correlation
of the signal above a measured nugget, not of raw readings. Owed, low priority.
p. 157 (geometric anisotropy): "the form of anisotropy observed most often in practice is a direction-dependent range", parameterised by an
angle and a ratio (eq. 6.8). Noted beside BF's p. 118 (the haul-road residual anisotropic along the road axis): the kernel's Gaussian
footprint is a geometric anisotropy with the angle set by the road bearing, which is the register's form for the `spatial twin' remark.
p. 207 (likelihood-ratio tests "predicated on ... increasing-domain asymptotics"; REML comparisons valid only across covariance structures)
earns a caution for M4: the marginal-likelihood comparison of Gaussian vs t is across likelihoods with the mean structure fixed, which is the
permitted case. pp. 32, 39, 57, 166, 216, 238, 399 earn nothing new (overview, exercises, index).
Reading two of two: the met83e comb (Stull, the pre-strip-list hand comb) -- its index holds thermo-diagram, front and thunderstorm pages
(120, 125, 157, 161, 335, 414, 433, 435, 438, 513, 515, 653) and the two already read (733, 749); it is retired without reading, and the
pedagogy strings that chose it are the ones strip_v1.csv now removes. The queue for the next turns: bay84a ch. 5.2 under `evidence; Ockham;
model class; transitional model'; Seinfeld disp83k/m/n only after the earlier chats' notes (v1.0.21-22) are checked for them.
References to find (TL/Gemini): Hughes & Haran 2013 (restricted spatial regression; J. R. Stat. Soc. B 75); Paciorek 2010 (spatial
confounding; Statist. Sci. 25); Zimmerman & Ver Hoef 2022 (RSR inference; Amer. Statist.); Hoeting et al. 2006 (model selection under spatial
dependence; Ecol. Appl. 16); Kelly et al. 2017 and Zheng et al. 2018 (OPC-type PM sensor nonlinearity, from Li et al. p. 136); Concas et al.
2021 (ACM Trans. Sens. Netw. 17, LCS calibration survey); Malings et al. 2019 (AMT 12, general calibration of low-cost gas sensors); Miskell
et al. 2019 (Atmos. Environ. 214, hierarchical sensor network); Hoi, Yuen & Mok 2009 (Atmos. Environ. 43, time-varying PM10 model).
## CN. Gelb, Kasper, Nash, Price & Sutherland 1974, Applied Optimal Estimation -- Sec. 4.4-4.7 (pp. 132-143), Sec. 8.1 (pp. 278-289) -- CEAR v1.0.24, 2026-10-15, Fable
Read from TL's scan (attached; OCR is rough, quotations checked against context). Two passages earn, one of them a warning the DLM paragraph owed.
Sec. 8.1 (pp. 278-281). Divergence comes in two kinds -- "apparent", where errors are "larger, albeit bounded, than those predicted by theory",
and "true", where they "eventually become infinite"; Example 8.1-1 is a filter that assumes a bias when the truth is a bias plus a ramp, and its
gain k(t) -> 0 so the estimate "diverges as x_1(0) t". The remedy of record is fictitious process noise: "if certain elements of Q are zero,
corresponding elements in the steady-state value of P, and consequently K, are zero. Thus ... the filter disregards new measurements ...
However, if these elements of Q are assumed to be nonzero, then ... the filter will always try to track the true system"; and "the choice of the
appropriate level of the elements of Q is largely heuristic". Earns one sentence (7.5, beside the Li et al. sentence of CG): a q^{1/2} at the
grid floor is exactly the vanishing-Q case this book warns about -- a filter that has stopped listening -- and the reason the report's reading
("no drift") is not that failure is that Q is ESTIMATED under M4 with the Student-t alternative scored against it, so the floor is a property of
the series and not a setting; the ramp of S11 was the bias-plus-ramp truth model tried and declined by marginal likelihood, which is the
test Gelb's Example 8.1-1 says a designer must run. Landed as v7.100az (two-branch patch: after the CG sentence if v7.100aw ran, else both).
Sec. 4.6, Example 4.6-1 (p. 141): with no noise driving the state "the theoretical prediction P(t) -> 0 should be viewed as unrealistically
optimistic, and should in practice be adjusted to account for other expected noise terms" -- the one-line version of the same point; cited
with the 8.1 pages. Sec. 4.5 (pp. 133-136): correlated measurement errors handled by state augmentation make R singular; the derived-measurement
route differences the observations -- noted for the hourly PM2.5 series, whose residual ACF of 0.72 at one hour (tab:screen) is the correlated
measurement error this section treats, and whose remedy here was aggregation to the day rather than augmentation. No sentence.
Sec. 7.6 (pp. 269-273): the covariance-analysis programme -- an n-state filter evaluated in an m-state truth model, with "an error budget showing
the contribution of each system state or driving noise ... both those that are modeled and those that are unmodeled" -- is the form a sensitivity
appendix for the kernel's omitted sink would take; noted for 8.3, no sentence yet. tab:adm: none changes. Queue: Gelb Sec. 5 (smoothing) when the
DLM's smoothed path is next revised; Talts et al. 2018 for the tab:pool calibration row.

## CP -- Talts, Betancourt, Simpson, Vehtari, Gelman 2018 (SBC, pp. 2-9); Mathieu-Campbell et al. 2024 (AMT 17:6735); Hanks et al. 2015 (Environmetrics 26:243)  [chat v1.0.25]

**Talts et al. 2018, read whole from the attached PDF (19 pp.).**
- p. 3, eq. (1): the data-averaged posterior returns the prior, so "any discrepancy between the data averaged posterior and the prior distribution indicates some error in the Bayesian analysis" -- the licence for testing a sampler without knowing the true posterior.
- p. 5, Thm 1: the rank of the prior draw among L exact posterior draws is "uniformly distributed across the integers [0, L]". p. 6, Alg. 1 is what hh_sbc_pool.py implements; the gray band is the 0.005-0.995 Binomial(N, 1/(L+1)) interval; "keeping N/B >= 20" bins.
- p. 7, Sec. 4.2 (the reading rule we used): a symmetric cup is over-dispersion, a cap is under-dispersion, and asymmetry is bias in the opposite direction -- "posterior samples biased to smaller values results in higher rank statistics". Our tau ranks had mean 0.58-0.59 of L on all three se designs: posterior tau biased low. That is the line the M3 sentence (v7.100ba) cites.
- p. 9, Sec. 5.1: MCMC output must be thinned to ~L effective draws or the histogram spikes at both ends; Alg. 2. We thinned 600 post-burn Gibbs draws to 99 (the chain's lag-1 autocorrelation on mu is ~0.3 here, so 600/99 is well past N/N_eff).
- p. 12, Sec. 6.2: the eight-schools centered parameterisation gives tau draws biased *above* the truth in HMC -- the funnel. Our defect is the opposite sign and a different cause (a grid density, not geometry), which is why the fix is a one-term Jacobian and not a reparameterisation.
- p. 15: the authors found global chi-square tests "did not perform particularly well" against the known failure modes; we report chi-square and the ECDF gap together and read the rank mean as the direction. Two sentences owed: M3 (landed in v7.100ba) and a METHOD_NOTES rule (CQ).

**Mathieu-Campbell, Guo, Grieshop, Richmond-Bryant 2024 -- the first of the two A4 papers.**
- p. 6735: RH is "the primary source of measurement error" in PurpleAir PM; the EPA Barkjohn model had "few sites in the southeastern US, the most humid region" -- five sites, four states (p. 6736). Zones 2A/3A; Savannah is in the study area.
- p. 6740, Table 1 (0.5 km buffer, hourly): Model 4 (PA, RH, T) RMSE 2.96, MAE 1.99, R^2 0.73 against Barkjohn RMSE 3.52, MAE 2.51; daily RMSE 2.24 vs 2.76. Error metrics fall "by 16-23 %".
- p. 6741, Table 2: the semi-supervised clustering splits at RH = 50 %; "the RH factor is 10 times greater in Cluster 2 (RH > 50 %) than Cluster 1" and the intercept is 5.5 ug/m3 higher -- the nonlinearity "associated with hygroscopic growth" emerges at RH 50 %.
- p. 6741: every retained PurpleAir reported RH 10-20 % *below* the nearest NOAA station, uncertainty rising with RH -- which bears directly on our RH >= 95 % fog predicate (8.4.5): a sensor-RH threshold of 95 % is a stricter ambient condition than it reads; KSAV relh is what hh_so2_storm_test uses, so the predicate is unaffected, but any receptor-RH correction would be.
- p. 6743: T640 FEMs carry "a positive bias of approximately 20 %" against other FRM/FEM -- the 1002 instrument in our FEM reconciliation is a T640; a sentence for 8.4 is staged (tex_staged/sec84_purpleair_rh_v1.tex), anchored by TL on the A4/correction-basis line.
- The second 2024 paper (physics-based calibration vs ML, file 71) is next turn's part 2.

**Hanks, Schliep, Hooten, Hoeting 2015 -- the paper behind Zimmerman-Ver Hoef p. 137 (READING_NOTES CJ).**
- p. 247, Sec. 5.1: Type-S error of RSR 0.218 against SGLMM 0.051 when the true model is the SGLMM; rising with the range of the random effect; p. 249 Table 1 (Gambia): RSR 0.70 vs SLM 0.069.
- p. 245-246: under a flat prior RSR's posterior mean is OLS and its variance is a *scaled-down* NS variance -- which is exactly why Zimmerman says "properly account for spatial correlation in the estimation of its variance": the eq:site estimator with day clusters + Driscoll-Kraay is the OLS-with-honest-variance route, not RSR.
- p. 252: "we recommend erring on the side of caution and employing the conservative SGLMM or RSR-PPD approaches". No TeX sentence owed beyond the C11 clause already in 7.4; one register row confirmed (eq:site: OLS + dependent-variance, not RSR).

## CQ -- Lahiri 2013, ch. 7 (pp. 175-186), and Meng, Wang, Tan, Liu, Xu 2025 (IEEE T-ITS 26:11647)  [chat v1.0.25]

**Lahiri, Resampling Methods for Dependent Data, ch. 7 `Empirical Choice of the Block Size' (OCR'd copy, attached).**
- p. 176, eqs (7.6)-(7.7) and Corollary 7.1 (p. 178): the MSE-optimal block length for bias and variance functionals is of order n^{1/3} (Kunsch 1989; Hall-Horowitz-Jing 1995); for a one-sided distribution function n^{1/4}, two-sided n^{1/5} (p. 181-182, eq. 7.20).
- For the network-shift weekly series n = 11-12 weeks, so n^{1/3} = 2.2-2.3 weeks: the mean block of three weeks (p = 1/3) set in v0.1.5 is the right order for a *variance*, which is what the stationary bootstrap supplies there; a block of 3 would be too long were the target a tail probability -- a reason the shift's intervals are read as se-based and not as bootstrap percentiles.
- p. 182: Politis and White (2003) give an automatic block-length rule from flat-top spectral estimates; p. 183-186: the Hall-Horowitz-Jing subsampling rule, with its pilot block and the caution that its iteration "is not guaranteed" to converge; Table 7.1 (p. 185) shows the MSE curve is flat near the optimum (l = 2-5 within 10% for the variance). Register consequence: p = 1/3 is defensible by order and by the flatness of the MSE near it; no block-length search is owed. One sentence for the 8.2 method clause is staged below rather than patched (the dlw is already dense); METHOD_NOTES CS records the rule.

**Meng et al. 2025, Bayesian procedures for modeling truck route choices.** Mixed C-logit with a commonality factor against route overlap (eq. 2, p. 11649), three Bayesian hierarchies fitted by mean-field variational inference on 8,550 GPS trips of ~170 heavy-duty drivers in Dallas (p. 11652). Findings that bear on Section 6 and S4: travel time is the dominant attribute with the lowest coefficient of variation across drivers (p. 11654); drivers avoid tolls with little heterogeneity; the value of travel-time savings runs $70-150 per hour (Table V, p. 11655) against FHWA's $25-200. Method points: the most informative prior (HBMCL2) did not predict best -- "a strongly informative prior that is not close to the truth would impede the model prediction" (p. 11655); choice sets were cut to 50 observed choices per driver, which is the sampling-of-alternatives step our connector problem would need once a gate series exists. Sentence owed to 6.x (carrier gain): the connector's minutes priced at the Dallas VTTS range give the per-trip gain a dollar scale that is still bounded by the gate wait of 30 min; staged, not patched, because 6.x was recomposed by aw/ax and its lead line is not in my view.

## CR -- Liss and Slinn (eds.) 1983, Air-Sea Exchange of Gases and Particles: Blanchard, `The sea-salt aerosol', pp. 422-427 (OCR'd copy, attached)  [chat v1.0.25]
- p. 423: upwind of Hawaii and from three North Atlantic weather ships (Lovett 1978, 1,821 samples, 15 m), sea-salt mass rises exponentially with wind over 5-35 m/s; p. 425 (Fig. 9): about the first power of wind below 10 m/s, the third near 20. Oahu tower, 19 m: 2-25 ug/m3 as the wind goes from 4 to 8 m/s (p. 425); tropical-Atlantic island means 20 ug/m3, sd 7-11 (p. 426).
- p. 426, the sentence that bears on C12: "Atmospheric stability, usually not reported with salt concentration data, exerts a major control. The more stable the atmosphere, the higher will be the low-level salt concentration for a given wind speed."
- p. 424: residence time of sea-salt particles is a day or two, so concentration tracks the integrated wind of the prior day rather than the local hour; p. 427 (Monahan et al. 1982): 0.3 um salt particles barely respond to wind while 15-17 um particles track whitecap area -- the PM2.5-relevant fraction is the slow one.
- p. 427: sea-salt dry deposition varies with about the cube of wind speed (Eriksson; McDonald, Unni and Duce 1982).
- Consequence for the report. C12 found onshore afternoons 0.2-0.7 ug/m3 dirtier at og and wv and attributed the sign to inland transport; Blanchard supplies a second reading of the same sign -- marine aerosol of order 10 ug/m3 total mass at the coast, a few ug/m3 of it below 2.5 um, carried in on the sea breeze and higher under stable stratification. The sea-breeze indicator therefore mixes two sources with one sign, and the within-sector contrast of the main model is unaffected because the indicator enters as a covariate, not as the port predicate. One sentence staged for C12's derivation box; the Slinn dry-deposition chapter (pp. 361-396: two-layer model, resistance form, pp. 382-396 `more problems') is the next comb -- its vocabulary is what hh_reading_graph needs as seeds: "deposition velocity|resistance|two-layer|spray scavenging|constant-flux".

## CS -- sens83a part 2 (Mensink-Jorba 2022, pp. 232, 240, 291, 326, 345), read whole from main  [chat v1.0.25]
- p. 232, Lenartz et al., `An evaluation of data-driven models': with enough live feeds (EEA portals, Sensor.Community, commercial stations) "a geostatistical interpolation could be performed, yielding air pollution forecast maps similar to the ones from much more complex modelling systems" -- the fusion-field sentence of BW is confirmed from the chapter's own abstract; and the standing caveat, regression and neural models cannot "predict unknown situations" nor "provide a better understanding of chemical and physical processes" (Zhang et al. 2012 via Lenartz), is the one-line reason this report fits a kernel and not a forecaster.
- p. 345, Piccoli et al.: model-vs-monitor uncertainty taken as ln(OBS) = alpha + gamma ln(MOD) + epsilon with alpha = 0, gamma = 1 imposed, by station type, Monte Carlo over the residual and the exposure-response interval -- a log-scale residual law for a modelled field against monitors that is the shape an A4 check of the Google fusion field against the FEM would take (tab:gaq rows), so it is noted for 8.4 when that comparison is written.
- p. 326, Ramacher et al.: population mobility omitted from exposure "is known to introduce substantial BIAS, especially on urban-scales" -- bears on the population-weighted delta (met/hh_pop_weighted_delta_v1.csv), which is a residence-weighted and not a presence-weighted number; a clause for tab:terrainpop's note, staged in METHOD_NOTES CV.
- pp. 240, 291: dust-centre and BVOC chapters, no yield. Comb defect to fix: p. 291 was selected on MathML pedagogy strings (`upper', `upper upper', `left parenthesis', `subscript', `baseline') -- these go into text_lit/terms_strip_v1.csv with slug_regex application2022, the same remedy the Stull pedagogy strings received (v0.5.4).

## CT -- Slinn, `Air-to-sea transfer of particles', in Liss and Slinn 1983, pp. 361-382 (comb dep86a run natively; pages are the book's)  [chat v1.0.25]
- Comb (hh_reading_graph, seeds deposition velocity | resistance | two-layer | spray scavenging | constant-flux | sea salt): the --question string returned is "deposition velocity;resistance;two-layer;spray scavenging;constant-flux;sea salt;deposition"; the seeds' own pages are pdf 372-408 (book 361-397); the top non-seed lifts are `deposition' (1.56), `gravitational settling' (1.08), `sea-salt aerosol' (1.15). text_lit/graph/*dep86a* on main after this push.
- p. 362: the dry flux is defined by the deposition velocity v_d = F_d / C; p. 369, Sec. 5.3, the two-layer model (Slinn and Slinn 1980): a constant-flux layer in which turbulence and settling carry particles down to height d, and a deposition layer in which impaction, slip and settling finish the job.
- p. 370: the turbulent transfer velocity through the upper layer is C_D u_h -- 0.65 cm/s for C_D = 1.3e-3 and 5 m/s, "about 1 cm/s"; gravity competes only for large particles (a >= 10 um gives v_g ~ 1 cm/s); the Stefan flow of evaporation is at most 0.2 cm/s; Brownian transfer over a 1 m scale is 1e-3 cm/s.
- pp. 372-373: inside the deposition layer the diffusion velocity scales as u_* Sc^{-1/2} (eq. 115), ~10 cm/s for light gases and "very much smaller" for 1 um particles (Sc ~ 1e6); the perfect-sink condition C(z_i) = 0 defines v_d (eq. 122); pp. 375-380: Williams' broken-surface coefficient and the wind-tunnel comparisons, with the author's own verdict that the Stokes-number dependence will prove a "gentler function" than 1e-3 / S.
- Arithmetic for 8.3. For PM2.5 mass (0.1-1 um) v_d is under 0.1 cm/s; a parcel takes 40-100 s to cross 200-500 m at 5 m/s; with a plume depth of 10 m the depleted fraction is v_d t / h < 0.001 x 100 / 10 = 1 %. The CJ clause in 8.3 that read the E-G increment as "trapping and a switched-off sink" is therefore restated: it is trapping; the sink is bounded at the per-cent level (patch_v7100bg). Register row for the kernel's omitted sink: closed as negligible at receptor range.
- Lahiri comb (boot85a): --question "block length;stationary bootstrap;moving block;variance estimation;optimal block;lengths;nonparametric plug-in;plug-in method"; the plug-in rule (Lahiri, Furukawa and Lee 2003) is pp. 191-200 and is the one method not yet in CQ -- next extract.
- Mensink-Jorba XXVIII comb (sens83b): --question "low-cost sensor;data fusion;street canyon;line source;ship emissions;low-cost sensors;low-cost;sensors;fusion"; the low-cost-sensor pages are pdf 196-216 and the fusion/ship pages 71-77 -- the chapter that pairs a low-cost network with a fusion field is the one 8.4's Lenartz sentence wants; next extract.

## CU -- Patton, Politis and White 2009 (correction to Politis and White 2004); Lahiri, Furukawa and Lee 2007 (NPPI), for the 8.2 block length  [chat v1.0.25]
- Why now: the 8.2 network-shift variance uses a stationary bootstrap with mean block three weeks (Politis-Romano 1994); CT left the Lahiri plug-in rule (book pp. 191-200) as the next extract, but the Lahiri text layer is 1.4 M characters and the connector cannot slice it by page, so this entry works from the two papers the book's rule descends from and leaves the page extract for TL's machine (command below).
- Patton, Politis and White (2009, Econometric Reviews 28(4): 372-375) correct the stationary-bootstrap constant of Politis and White (2004): b_SB = (2 G^2 / D_SB)^{1/3} n^{1/3}, with G = sum_k |k| gamma(k), D_SB = 2 g(0)^2 and g(0) = sum_k gamma(k) (the 2004 paper's D_SB was wrong; the circular-block constant D_CB = (4/3) g(0)^2 is unchanged).
- Reproduced natively before use: for AR(1) rho = 0.7 at N = 200 the formula returns 11.47 (SB) and 13.12 (CB), the correction note's own table values; the code is the one-line acf form in METHOD_NOTES CY.
- Applied to this record: pooled weekly rho_1 = 0.14 at n = 12 post weeks gives 0.99 weeks; adding rho_2 = 0.2 (the lag-2 dependence 19 of 61 station-windows show) gives 1.71 weeks; at the full 57-week span it would be 2.87. Three weeks is therefore longer than the variance-optimal block at the window length that is actually bootstrapped -- the conservative side for bias, the costly side for the variance of the variance estimate.
- Lahiri, Furukawa and Lee (2007, Statistical Methodology 4: 292-321) replace the plug-in's analytic G and g(0) by a jackknife-after-bootstrap estimate of the bias and variance of the block-bootstrap variance estimator (the NPPI rule); their own caution is that at very short n the plug-in constants are themselves unstable. At n = 12 that caution governs: the rule is used here as an order-of-magnitude check, not as a selector.
- Consequence for the TeX (patch_v7100bh): the 8.2 dlw now states the block, the PPW-2009 range 1.0-1.7 weeks, and that the shorter block is the pre-registered sensitivity; bibitem pattonpolitiswhite2009.
- Next extract (TL, one line): python -c "import re;t=open(r'text_lit/dbx_cear/Resampling Methods for Dependent Data (2003) Lahiri.txt',encoding='utf-8').read();i=t.find('=== p.191 ===');j=t.find('=== p.201 ===');open('text_lit/excerpts/lahiri_p191-200.md','w',encoding='utf-8').write(t[i:j])"  -- under 18 KB, so it travels whole next turn.

## CV -- Karner, Eisinger and Niemeier 2010; Zhu et al. 2002: how far a road's plume reaches, for the foundation panel  [chat v1.0.25]
- Why now: the TeX had never shown that counted traffic and residential PM2.5 coincide the way dispersion requires (TL, 2026-10-16). Before that test, the range axiom D4 needs its source.
- Karner et al. 2010 (ES&T 44(14): 5334-5344), a synthesis of 41 roadside studies: with edge-of-road normalisation almost all pollutants decay to background by 115-570 m from the edge of the road (160-570 m with background normalisation). The decay falls into three groups: a 50% drop by 150 m (CO, some UFP number), steady decay over the whole range (benzene, NO2), and *no trend with distance* for PM mass. The studies are daytime.
- Zhu et al. 2002 (Atmos. Environ. 36: 4323-4335), I-710 with heavy-duty diesel traffic: UFP number at 150 and 300 m downwind is statistically within the variation of the 300 m upwind background.
- Consequence for this record: the nearest counted segment is 0.63 km from wv, 0.89 km from og and 1.31 km from hh, and the station points are 0.96-6.18 km away (trilaterated, tab:coincide). A daytime PM2.5-mass coincidence at that range is not what one road's plume produces, so a light-wind, stable-hour coincidence is the only admissible dispersion one (D4), with Turner p. 44 for the ground-level maximum in stable conditions.
- What the existing run shows against that: in u < 3 m/s the lag-0 coefficient excludes zero in 7 of 9 receptor-station cells, both port-free cells among them (wv-510649 0.296 [0.076, 0.497]; hh-510649 0.262 [0.008, 0.560]); at og it is near zero in 3-5 m/s and positive again above 5 m/s, which a single road diluted as 1/U does not produce.

## CW -- Lahiri 2003, Resampling Methods for Dependent Data, ch. 7 sec. 7.2-7.4 (book pp. 182-188; text_lit/excerpts/lahiri_p191-200.md, pdf pp. 191-197)  [chat v1.0.25]
- p. 182: the optimal block is a level-3 parameter (it depends on the sampling distribution of a bootstrap estimator), so estimating it takes two rounds of resampling; the two general methods are Hall, Horowitz and Jing (1995, subsampling plus bootstrap) and Lahiri, Furukawa and Lee (2003, jackknife-after-bootstrap). For the variance functional only, Politis and White (2003) plug flat-top-kernel estimates into the leading term of Corollary 7.1 -- the rule CU used, in its 2009 corrected form.
- p. 182, eq. 7.20: for two-sided distribution functions the optimal block is of order n^{1/5}, smaller than the n^{1/3} of the variance; symmetric intervals want shorter blocks than one-sided ones.
- pp. 183-184, eqs. 7.21-7.26: HHJ estimate MSE by subsamples of length m, minimise over the block, rescale by (n/m)^{1/(r+2)}; consistency needs stationarity and summable strong mixing; the method depends on m and the pilot block, and its iteration need not converge.
- pp. 184-186, Tables 7.1-7.2 (n = 125, AR-type model with centred chi-square innovations): the variance MSE is 2.358, 2.157, 2.221 at blocks 2, 3, 4 -- flat around the optimum of 3; HHJ found the right mode, but 35 of 500 variance runs and 137 of 500 distribution-function runs cycled without converging.
- p. 187, eq. 7.32: the NPPI leading term is l0 = (2 B^2 / (r v))^{1/(r+2)} n^{1/(r+2)}, with r = 1 for bias and variance; B and v are estimated nonparametrically (eqs. 7.37-7.39), v by the jackknife-after-bootstrap.
- Consequence for 8.2: at n = 12 weeks both empirical selectors are outside the regime the book tests (n = 125), and the variance MSE is flat near its optimum; the PPW-2009 order-of-magnitude range of CU (1.0-1.7 weeks) and the three-week block differ by less than the flat region spans, so the 1.5-week sensitivity of CY remains the test, not a selector run.
- Consequence for the foundation test: the day-block bootstrap of tab:coincidetest uses one-day blocks while the hourly anomaly is dependent to 48-61 h (tab:acf); its intervals are therefore, if anything, too narrow -- which strengthens a null D2 and D3, since a wider interval cannot create an exclusion of zero.

## CX -- Zimmerman and Ver Hoef 2024, Spatial Linear Models for Environmental Data, pp. 25-26, 118, 235, 269 (text_lit/extracts/...stat85d2.part1.txt)  [chat v1.0.25]
- pp. 25-26, Example 1.4 (Red Dog haul road, Cape Krusenstern): log lead in moss against log distance from the road, side of road and year; the questions the book poses are ours in another medium -- is there a distance relation, does it differ by side, did a change in how the trucks run (hydraulic covers after 2001) change it.
- p. 118: after the covariates the residual sill falls about ten-fold (about 2.0 to 0.2) but residual spatial correlation remains; the raw semivariogram is longest along the road's 45-degree axis and the residual one loses that anisotropy -- the road direction lives in the mean, not in the residual. The book's question, `do we still need to fit a spatial model?', is answered by the residual semivariogram, not by assumption.
- Transfer to this record: the analogue of the directional semivariogram is the cone test of tab:coincidetest. After the hour-by-month mean is removed, the PM2.5 residual shows no road-aligned structure at any receptor (no D2 exclusion), so the counted roads are not in the mean either, and the residual dependence that remains is temporal (48-61 h) -- which is what the day clusters and DK3 handle, and what the one-day bootstrap blocks under-handle.
- p. 235: REML on a constant-mean model gives a ridge between partial sill and range, with optima outside the data's range -- covariance parameters are weakly identified even with dozens of sites. With three to four receptors a spatial random field is not identifiable at all, which is the reason site fixed effects and day-clustered errors are the defensible structure here, and the reason the pooled estimate needs the cross-site error covariance estimated by resampling rather than by a fitted spatial covariance.
- p. 269: the year effect has P = 0.118 and is not declared; the twin of our refusal to attribute, already in 8.
- Wish: Zimmerman-Ver Hoef ch. on spatio-temporal or repeated-measures extensions (pages not yet extracted) and the restricted-spatial-regression pages around p. 137 behind the Hanks 2015 note.

## CY -- Li, Hoi, Mok and Yuen 2023, Air Quality Monitoring and Advanced Bayesian Modelling, ch. 5.3-5.5 (text_lit/extracts/...bay84a.part2.txt, book pp. 263-293)  [chat v1.0.25]
- p. 263: a regression whose coefficients are fixed after training is non-adaptive; the remedy the authors adopt is to let the coefficients move.
- p. 264, eqs. 5.31-5.35: the adaptive model z_k = beta_{0,k} + sum_j beta_{j,k} x_{j,k} + n_k, n_k ~ N(0, s2), with the parameter vector as the state, beta_{k+1} = beta_k + F_k -- the dynamic linear model, estimated by the standard Kalman filter (Kalman 1960; Gelb 1974, already on our shelf).
- p. 269, sec. 5.3.2-5.3.3: the prediction and update steps; the perturbation covariance Q and the noise variance s2 set the Kalman gain (large s2, small gain) and are chosen by the Bayesian evidence, not by hand.
- p. 293, Table 5.4 and eqs. 5.145-5.146: dynamic Bayesian model averaging -- several Kalman-filter candidates run in parallel, each step's model evidence is a likelihood times an Ockham factor that penalises the less robust candidate, and the posterior model probabilities are recursed; the worked example is a PurpleAir PM2.5 record.
- Transfer: the exposure question becomes a model-choice question at the daily unit. Candidates M0 (no traffic), M1 (traffic in the same hours: the shared clock), M2 (transport-aligned dose), M3 (both), each a DLM with random-walk coefficients so that the traffic coefficient may ebb and flow. Implemented as hh_dbma_exposure.py v0.1; selftest: in a dose world p(M2 or M3) = 1.00; in a clock world p(M1) = 0.75 and p(M2) = 0.00.
- Why it answers TL's `ebbs and flows': a fixed slope averages a coefficient that changes with season and regime; the DLM lets it move and the DBMA weight says, day by day, which exposure definition the receptor follows.

## CZ -- Zimmerman and Ver Hoef 2024, pp. 155-157, 166, 207, 216, 238, index pp. 305, 319-327 (text_lit/extracts/...stat85b.part2.txt)  [chat v1.0.25]
- pp. 155-156: the nugget effect makes a realisation granular; the partial sill is the covariance at vanishing distance less the nugget; the practical range of the exponential is about 3 alpha (from exp(-r/alpha) = 0.05). Transfer: our hourly anomaly's `range' in time is the 48-61 h at which the autocorrelation first falls below 0.1 (tab:acf), the temporal analogue of a practical range, and it is what fixes the 3-day block.
- p. 157, eq. 6.8: geometric anisotropy -- the range depends on direction, written with an anisotropy angle phi and ratio tau, rho(||T R h|| / alpha). Transfer: plume transport makes the space-time covariance of a pollutant anisotropic along the wind, which is what the cone and trajectory tests try to detect; with three receptors the angle and ratio cannot be estimated, so direction enters as a predicate on the wind, not as a covariance parameter.
- p. 207, sec. 8.5: choosing explanatory variables while ignoring residual correlation tends to select too few and to predict worse (Hoeting et al. 2006); the likelihood-ratio test is justified only under increasing-domain asymptotics; REML likelihoods may compare covariance structures but not mean structures. Transfer: the model average of hh_dbma_exposure compares mean structures (which traffic regressor) by the full Kalman-filter likelihood, not by REML, so it is on the side of the rule the book permits; and its random-walk coefficients absorb part of the residual dependence the book warns about.
- p. 216: AIC and BIC against minus twice the log-likelihood across nested mean structures, independent against spatially correlated errors -- the penalised comparison our model average performs through its evidence and Ockham factor.
- Index: spatio-temporal covariance and separability (pp. 305, 319-327: rectangular space-time data, rotating panels, separable and non-separable forms). Next extract, since tab:sep rests on a separability claim and the book's own test should be set beside ours.

## DA -- Zimmerman and Ver Hoef 2024, pp. 32, 55, 57, 79, 137 (text_lit/extracts/...stat85b.part1.txt)  [chat v1.0.25]
- p. 32: estimating the covariance parameters lets the data inform the dependence, at the cost of complicating inference on beta; OLS ignores heteroscedasticity and residual correlation but its residuals are what one formulates the covariance from.
- p. 55 and Exercise 2.12 (p. 57): the error splits as e(s) = Z(s) + delta(s), a smooth process plus independent measurement error; the variance of delta is the nugget. Transfer: each PurpleAir record carries a delta the T640 pairing estimates (8.4.1); in the daily model average the s2 of each Kalman candidate absorbs that nugget, which is why s2 is chosen by evidence and not fixed.
- p. 79: the separability diagnostic -- the matrix of sample autocorrelations at paired lags should be close to rank one, judged by a scree of its eigenvalues; already the form tab:sep uses (`Zimmerman p.79 scree form').
- p. 137: restricted spatial regression and the Hughes-Haran variant `yield inferior inferences' and are discouraged; the recommendation is GLS on the original spatial model, or OLS with the spatial correlation carried into its variance. Bias from spatial confounding arises only when the regressor is random and correlated with the spatial random effect (Paciorek 2010); Lennon (2000) and Hanks et al. (2015) show OLS significance overstated for strongly autocorrelated regressors.
- Transfer: (1) the site model's route -- OLS for delta_s with day-clustered and Driscoll-Kraay variances -- is the route the book recommends over restricted regression. (2) The TIMING-ONLY verdict is the temporal form of confounding the page describes: the traffic regressor is random and correlated with the residual process through the shared weekday and diurnal clock, so its OLS slope at og is significant without being a plume. The remedy is the one tab:coincidetest and the transport contrast already apply -- a regressor component the clock cannot carry (arrival through the wind) -- and the model average confirms that component carries nothing.

## DB -- Kass and Raftery 1995; Raftery, Karny and Ettler 2010; Hu et al. 2009; Choi et al. 2012 (TL's literature dump, 2026-10-16)  [chat v1.0.25]
- Kass and Raftery 1995, p. 777: the 2 ln B scale -- 0-2 not worth more than a bare mention, 2-6 positive, 6-10 strong, above 10 very strong; the log Bayes factor equals the difference in log predictive scores, so it measures relative predictive success without assuming either model true. p. 782: a prior with very large spread on the tested parameter forces the Bayes factor toward the null (Bartlett's paradox); priors on tested parameters must be proper and not too diffuse; sensitivity is checked by halving and doubling the hyperparameters (sec. 5.2).
- Transfer: the P0 = 10 against P0 = 1 rerun is that sensitivity check. At P0 = 1 the margins shrink (hh-510129, M0 over M2: 2 ln B 4.3 against 6.3) but the reading holds in 8 of 9 cells (M0 majority) and hh-510129 stays below the 0.5 rule (M2 + M3 = 0.45).
- Raftery, Karny and Ettler 2010, eqs. 1-8, 16-26: dynamic model averaging -- each candidate a Kalman-filter regression with forgetting lambda, model probabilities flattened by an exponent alpha with a floor c = 0.001/K, updated by the one-step predictive density; with alpha = 1 it reduces to recursive static BMA, and the posterior-odds ratio is an exponentially age-weighted sum of per-sample log Bayes factors (eq. 26). lambda = alpha = 0.99 used, results insensitive in 0.97-0.995. Prior: beta_0 = 0, variance s_j^2 = Var(y) divided by Var(x_j); observation variance V estimated recursively by moments. Model check: standardised residuals of the model-averaged predictive (p. 64).
- Transfer: hh_dbma_exposure follows this scheme except three points the paper fixes -- the floor c (absent; a long run of bad days can zero a model), the reference prior variance Var(y) for standardised regressors (we used fixed P0), and the predictive residual check (not yet run). With alpha = 0.99 our mean probabilities summarise roughly 100-day windows, the paper's effective window 1/(1 - alpha).
- Hu et al. 2009 (Atmos. Environ. 43: 2541-2549): before sunrise, with winds 0-1 m/s under a surface inversion, freeway UFP stays elevated to about 2,000 m downwind and 600 m upwind; the downwind decay constant is 0.0018 per m before sunrise against 0.0098 by day.
- Choi et al. 2012 (Atmos. Environ. 62: 318-327): the same extension at four freeways, K_x = 1.4-3.3 x 10^-3 per m before sunrise against 2.0 x 10^-2 by day (Eq. 5); 39% of the UFP peak remains at 500 m and 19% at 1,500 m; but PM2.5 mass peaks only 2.2-5.9 ug/m3 above background and is near background by 1,500 m (Table 4).
- Transfer, computed natively: for freeway-scale traffic the night PM2.5 increment is at most 2.5 ug/m3 at wv (600 m from the I-516 route), 1.4 at hh (1.04 km) and 0.05 at og (3.4 km); by day it is below 10^-4 at all three. og is outside the physical range of any counted route; wv and hh are inside it only before sunrise. Written as foundation line 23 (v7.100bo); the night subset is the next transport run.

## DC -- Cameron, Gelbach and Miller 2011, Robust inference with multiway clustering (JBES 29: 238-249)  [chat v1.0.25]
- sec. 2.2, eqs. 2.8-2.11: with two non-nested cluster dimensions, V = V_G + V_H - V_GH -- one-way cluster-robust variances on each dimension, less the variance clustered on their intersection; each piece is an ordinary one-way computation.
- sec. 2.3: one-way cluster-robust errors are biased down with few clusters; the small-sample factor c = G/(G-1) (N-1)/(N-K) is applied per component; a non-positive-definite V is repaired by zeroing negative eigenvalues (Politis 2007).
- sec. 2.4 and the asymptotics: the method needs G and H both to grow; the authors' rule of thumb is that D-way clustering needs about D times the clusters one-way clustering would.
- sec. 3.2 (Bertrand-Duflo-Mullainathan placebo laws, errors correlated over states and years): heteroscedastic-robust errors reject a true null 92% of the time, one-way clustering 10-20%, two-way 7%.
- Transfer: our sites are three, so clustering on site is out of reach, and two-way site x day clustering is not justified either. The cross-site correlation that understates the pooled se lives in the shared days, so the remedy for open item 1 is a stacked site model with day clusters (H = 140-471 days), which picks up within-day cross-site covariance as one-way clustering on the dimension that has many clusters. That is now Oath line 6 of the aggregation panel (v7.100bp) and replaces the joint-bootstrap plan where they agree.

## READING_NOTES add DD (2026-10-16, CEAR v1.0.27) — corpus-seeded grep plan: Venkatram & Horst (2006), *Approximating dispersion from a finite line source*

**Why this file now.** The foundation panel (D1–D4, T1–T4) tested road→receptor transport with a bearing cone and a back-trajectory arrival flag. Both treat the road as a point or a line that either is or is not upwind. The line-source literature in the repo gives the quantity we never computed: the expected dilution of a finite line source at an oblique wind angle, which is a *weight*, not an indicator. Reading proceeds by the corpus terms (text_lit/terms/2006_Approximating_dispersion_from_a_finite_line_source_terms.csv), then grep, then the equations.

**Top distinctive stems (score, book count):** receptor (17.1, 24), angles (13.6, 14), Calder (13.0, 9), line (12.3), source (12.1), approximation (12.0, 45), wind (11.4), downwind (10.7), Luhar (10.7, 6), integral (10.1, 16), angle (8.6), Esplin (8.1, 11), distances (8.0), finite (7.1), exact (7.0), normalized (5.5), segment (5.4), effective (3.6), stability (3.3).

**Grep plan (ordered):** `Calder` → the classic oblique-wind approximation C ∝ 1/(u cos θ); `Esplin` → the correction that keeps the approximation finite as θ → 90°; `Luhar` → the Luhar–Patil comparison that bounds the error; `normalized` + `exact` → the figure comparing approximation to the exact integral over the line; `segment` → how a long road is cut into finite segments; `effective` → the effective wind speed/angle definitions; `stability` → σ_z dependence that sets the 1–6 km decay.

**What it will give the TeX (pre-stated, to be checked against the equations when the grep returns):**
1. A per-hour dilution weight w(θ, u, x) = f(cos θ) · g(x, σ_z(stability)) for each receptor–segment pair, replacing the ±cone indicator used in eq:cone. The exposure becomes a dose X̃_{s,t} = Σ_segments q_seg,t · w, which is the quantity D2 and T2 should have conditioned on.
2. An angular reach test: the Calder form says concentration grows as the wind becomes parallel to the road (θ → 90° from the normal) until the finite-length (erf) terms cut it off. Our cone test discarded exactly those near-parallel hours. That is a specified reason why the cone null is weak evidence, independent of the equivalence caveat.
3. The error bound (Luhar comparison) gives the tolerance for calling X̃ an approximation rather than a model.

**Fits with:** CV/CZ (foundation panel), DA (route-line test), DC (back-trajectory test), DB (Zimmerman p.118 haul-road example: road direction vanishes once covariates are fitted — X̃ is the covariate that example says to fit).

**Owed next turn:** grep the dbx text for `Calder`, `Esplin`, `Luhar` with ±40 lines; transcribe the approximation and its correction into a SIGNPOST panel (Stage: finite line, oblique wind; Oath: Gaussian crosswind; Note: Calder; Correction: Esplin; Staircase: error vs θ; Status: weight defined); add `--weight calder` to hh_transport_coincidence.py.

## READING_NOTES add DD (2026-10-16, CEAR v1.0.27) — corpus-seeded grep plan: Venkatram & Horst (2006), *Approximating dispersion from a finite line source*

**Why this file now.** The foundation panel (D1–D4, T1–T4) tested road→receptor transport with a bearing cone and a back-trajectory arrival flag. Both treat the road as a point or a line that either is or is not upwind. The line-source literature in the repo gives the quantity we never computed: the expected dilution of a finite line source at an oblique wind angle, which is a *weight*, not an indicator. Reading proceeds by the corpus terms (text_lit/terms/2006_Approximating_dispersion_from_a_finite_line_source_terms.csv), then grep, then the equations.

**Top distinctive stems (score, book count):** receptor (17.1, 24), angles (13.6, 14), Calder (13.0, 9), line (12.3), source (12.1), approximation (12.0, 45), wind (11.4), downwind (10.7), Luhar (10.7, 6), integral (10.1, 16), angle (8.6), Esplin (8.1, 11), distances (8.0), finite (7.1), exact (7.0), normalized (5.5), segment (5.4), effective (3.6), stability (3.3).

**Grep plan (ordered):** `Calder` → the classic oblique-wind approximation C ∝ 1/(u cos θ); `Esplin` → the correction that keeps the approximation finite as θ → 90°; `Luhar` → the Luhar–Patil comparison that bounds the error; `normalized` + `exact` → the figure comparing approximation to the exact integral over the line; `segment` → how a long road is cut into finite segments; `effective` → the effective wind speed/angle definitions; `stability` → σ_z dependence that sets the 1–6 km decay.

**What it will give the TeX (pre-stated, to be checked against the equations when the grep returns):**
1. A per-hour dilution weight w(θ, u, x) = f(cos θ) · g(x, σ_z(stability)) for each receptor–segment pair, replacing the ±cone indicator used in eq:cone. The exposure becomes a dose X̃_{s,t} = Σ_segments q_seg,t · w, which is the quantity D2 and T2 should have conditioned on.
2. An angular reach test: the Calder form says concentration grows as the wind becomes parallel to the road (θ → 90° from the normal) until the finite-length (erf) terms cut it off. Our cone test discarded exactly those near-parallel hours. That is a specified reason why the cone null is weak evidence, independent of the equivalence caveat.
3. The error bound (Luhar comparison) gives the tolerance for calling X̃ an approximation rather than a model.

**Fits with:** CV/CZ (foundation panel), DA (route-line test), DC (back-trajectory test), DB (Zimmerman p.118 haul-road example: road direction vanishes once covariates are fitted — X̃ is the covariate that example says to fit).

**Owed next turn:** grep the dbx text for `Calder`, `Esplin`, `Luhar` with ±40 lines; transcribe the approximation and its correction into a SIGNPOST panel (Stage: finite line, oblique wind; Oath: Gaussian crosswind; Note: Calder; Correction: Esplin; Staircase: error vs θ; Status: weight defined); add `--weight calder` to hh_transport_coincidence.py.

## READING_NOTES add DD (2026-10-16, CEAR v1.0.27) — corpus-seeded grep plan: Venkatram & Horst (2006), *Approximating dispersion from a finite line source*

**Why this file now.** The foundation panel (D1–D4, T1–T4) tested road→receptor transport with a bearing cone and a back-trajectory arrival flag. Both treat the road as a point or a line that either is or is not upwind. The line-source literature in the repo gives the quantity we never computed: the expected dilution of a finite line source at an oblique wind angle, which is a *weight*, not an indicator. Reading proceeds by the corpus terms (text_lit/terms/2006_Approximating_dispersion_from_a_finite_line_source_terms.csv), then grep, then the equations.

**Top distinctive stems (score, book count):** receptor (17.1, 24), angles (13.6, 14), Calder (13.0, 9), line (12.3), source (12.1), approximation (12.0, 45), wind (11.4), downwind (10.7), Luhar (10.7, 6), integral (10.1, 16), angle (8.6), Esplin (8.1, 11), distances (8.0), finite (7.1), exact (7.0), normalized (5.5), segment (5.4), effective (3.6), stability (3.3).

**Grep plan (ordered):** `Calder` → the classic oblique-wind approximation C ∝ 1/(u cos θ); `Esplin` → the correction that keeps the approximation finite as θ → 90°; `Luhar` → the Luhar–Patil comparison that bounds the error; `normalized` + `exact` → the figure comparing approximation to the exact integral over the line; `segment` → how a long road is cut into finite segments; `effective` → the effective wind speed/angle definitions; `stability` → σ_z dependence that sets the 1–6 km decay.

**What it will give the TeX (pre-stated, to be checked against the equations when the grep returns):**
1. A per-hour dilution weight w(θ, u, x) = f(cos θ) · g(x, σ_z(stability)) for each receptor–segment pair, replacing the ±cone indicator used in eq:cone. The exposure becomes a dose X̃_{s,t} = Σ_segments q_seg,t · w, which is the quantity D2 and T2 should have conditioned on.
2. An angular reach test: the Calder form says concentration grows as the wind becomes parallel to the road (θ → 90° from the normal) until the finite-length (erf) terms cut it off. Our cone test discarded exactly those near-parallel hours. That is a specified reason why the cone null is weak evidence, independent of the equivalence caveat.
3. The error bound (Luhar comparison) gives the tolerance for calling X̃ an approximation rather than a model.

**Fits with:** CV/CZ (foundation panel), DA (route-line test), DC (back-trajectory test), DB (Zimmerman p.118 haul-road example: road direction vanishes once covariates are fitted — X̃ is the covariate that example says to fit).

**Owed next turn:** grep the dbx text for `Calder`, `Esplin`, `Luhar` with ±40 lines; transcribe the approximation and its correction into a SIGNPOST panel (Stage: finite line, oblique wind; Oath: Gaussian crosswind; Note: Calder; Correction: Esplin; Staircase: error vs θ; Status: weight defined); add `--weight calder` to hh_transport_coincidence.py.

## READING_NOTES add DE (2026-10-16, CEAR v1.0.27) — Venkatram, A., & Horst, T. W. (2006). Approximating dispersion from a finite line source. *Atmospheric Environment, 40*(13), 2401–2408. Read from text_lit/excerpts/venkatram2006_ascii.md (17,173 chars; the PDF layer's minus signs and "fi" ligatures are lost, so the sign conventions below were re-derived and checked numerically).

**What the paper does.** Line source Y₁Y₂ on the Y-axis, receptor (X_r, Y_r), wind at angle θ to the road normal, ground-level Gaussian point sources of strength q dY (Eqs. 1–3). No closed form exists for the integral because σ_y, σ_z depend on the per-source downwind distance x_r(Y_s). Calder (1973) and Esplin (1995) replace x_r by the effective distance X_r / cos θ (Eq. 4) and get Eq. 5, C = q |erf u₁ − erf u₂| / (√(2π) U cos θ σ_z^eff), with Calder's infinite-line form Eq. 7, C = √(2/π) q / (U cos θ σ_z^eff). Luhar & Patil (1989) printed Esplin's form and mistakenly called it exact. The authors' alternative (Eq. 8–10, "HV"): keep the effective distance only for σ_z, let σ_y vary with Y_s through the end-point distances, integrate under the small-crosswind assumption, and exclude any end of the line that is downwind of the receptor by setting t_i = ±∞ (Eq. 11; +∞ for θ > 0, −∞ for θ < 0). Reference "exact" = 10⁵ point sources, Briggs urban D-class curves (Eq. 12): σ_z = 0.14x(1+0.0003x)^−½, σ_y = 0.16x(1+0.0004x)^−½.

**Results (Figs. 2–6).** Near the road the concentration is nearly independent of θ (Calder): the fall of the normal wind U cos θ is offset by the growth of σ_z at the oblique distance; if σ_z ∝ x it is exactly independent. LE is good at small X_r and small θ, over-predicts at large θ because σ_y at X_r/cos θ is too small, and "blows up" at 90°. HV errors exceed 1 % only beyond ~80° at 0.01–0.1L, and at 0.5L–L only where the normalised concentration is < 10⁻²; errors exceed 10 % only below 10⁻³. Stability: HV is worse for A–B (convective) than for D; C and E–F behave like D.

**Verified natively (hh_linesource_weight.py --selftest).** C(45°)/C(0°) = 1.001 at X_r = 10 m (Calder); HV worst error 0.6 % for |θ| ≤ 60° at 0.1L and 0.5L; at (0.5L, mid-line, 60°) HV err 0.6 % vs LE err 201 %; LE/exact = 29 where one end of the line is downwind (no Eq. 11 rule in LE). The sign convention that reproduces these is x_r = X_r cos θ − (Y_r − Y_s) sin θ, y_r = (Y_r − Y_s) cos θ + X_r sin θ.

**What it changes for us (method upgrade, directive "readings → methods").**
1. The bearing cone (eq:cone) is an indicator; Calder's result says the plume still arrives for near-parallel winds the cone excluded. The exposure becomes a dose X̃_{s,t} = Σ_j q_{j,t} w_{sj}(θ, U, class) with w in s m⁻² (concentration per unit line emission).
2. Our receptors are 1–6 km from the routes, i.e. X_r/L ≥ 1 for the 1-km route pieces — outside the paper's tested 0.01–1L. So the hourly weight uses the exact integral on ≤ 250 m segments (a far receptor sees each short segment almost as a point) and reports HV beside it.
3. Assumptions now explicit and checkable: Gaussian crosswind profile; steady wind within the hour (KSAV–1002 alignment); ground-level release; Briggs urban curves by hour's Pasquill class; no removal over the trip (conversion and deposition < 6 %, 8.4.5). Convective hours (A–B) get the exact integral only, per Fig. 6.
4. Pre-registered rule for the weighted D2 rerun is in METHOD_NOTES DM and in the new TeX panel.

**Grep terms that paid off:** Calder, Esplin, Luhar, "effective distance", erf, "downwind of the receptor", Briggs, "normalized". **Not found in this paper (owed elsewhere):** elevated sources, deposition, chemistry — none, as expected from the terms table.

## READING_NOTES add DF (2026-10-16, CEAR v1.0.27) — reading graph on Schulte & Venkatram (2018), *Urban Transportation and Air Pollution* (graph_disp86a_stdout.txt)

**Run.** 182 pages, 81 candidates → 73 nodes, 1025 PMI edges, global PageRank (none of the seed phrases occurs verbatim, so the graph ranked the whole book). Top stems and bigrams: *depressed* (0.0236; pp. 12, 17, 80, 82, 97, 98), turbulence, spread, *mean wind*, velocity, horizontal, *stable*, *plume spread*, length, *traffic emissions* (pp. 92, 102, 110–113), roadway, urban quality, wind speed, unstable, formulation, *atmospheric boundary* (pp. 25, 36, 44–47), dispersion. Strongest edges: terrain–flat terrain, point source–elevated point, micrometeorology–dispersion, urban quality–impact highways, unstable–unstable conditions, Coriolis–pressure gradient, highway–impact highways.

**What the ranking tells us before reading a page.** The book's own emphasis is (i) *depressed* roadways — the cut sections where a highway runs below grade, which is the I-516 configuration near Woodville and the case where the Briggs flat-terrain σ curves in our Oath 2 are least defensible; (ii) stable/unstable classification through the atmospheric boundary layer and Monin–Obukhov scaling rather than Pasquill classes; (iii) traffic emissions as the source term (pp. 92–113), the quantity our H count stands in for.

**Pre-registered page plan for DG (next turn).** Excerpt pp. 10–19 (formulation, mean wind, plume spread), pp. 80–98 (depressed roadway, solid barrier, impact of highways), pp. 44–47 (boundary layer). Questions to answer from the text, written now: (a) how large is the near-field initial σ_z for a depressed section and does it change the 1–6 km weight materially? (b) does the book give a σ_z(x) under Monin–Obukhov scaling we can substitute for Briggs when KSAV gives u* and L? (c) what emission factor per heavy vehicle does it use, so H·w can become a concentration rather than a relative dose?

**Fits with.** DE (line-source weight: Oath 2 is the Briggs assumption this book can tighten), DM §4 (assumption table row "Briggs urban curves": the book is the sensitivity source), CV (foundation panel).

## READING_NOTES add DG (2026-10-16, CEAR v1.0.27) — Schulte, N., & Venkatram, A. (2018). *Urban Transportation and Air Pollution*, ch. 3 close and ch. 4 "The Impact of Highways on Urban Air Quality", pp. 80–94 (text_lit/excerpts/schulte2018_p80-98.md; the connector returned pp. 80–94, the remainder on depressed roads and vegetation is still owed)

**Scope the chapter sets (pp. 82–83).** Methods apply to primary emissions within a few kilometres of the road; secondary formation, chemistry and dry/wet deposition are excluded, and the authors call this no practical limitation because traffic pollutants mix through the boundary layer before those processes matter. This is the same scope as our Oath 3 and supports leaving removal out of the weight.

**Line source (pp. 83–86).** Eqs. 4.1–4.6 restate Venkatram & Horst 2006: concentration as an integral over elemental sources (4.2), the Luhar–Patil effective distance (4.3), the HV form with end-point σ_y and the sign rule through y_d = x_d / tan θ (4.4–4.5), Calder's infinite line (4.6) and his insensitivity argument. New here: Eq. 4.7, an elevation factor f(z_s, z_r) with ground reflection, "exact when the wind is perpendicular … for all source and receptor heights", degrading when z_s > 2σ_z.

**Modeling a highway (pp. 86–89).** (i) Each lane is a line source (RLINE). (ii) Vehicle wakes add an initial vertical spread: σ²_z,hwy = h₀² + σ_z², h₀ ≈ vehicle height (Eq. 4.8); it matters only very near the road. (iii) The cos θ denominator is replaced near 90° by (σ_z(X_r) + σ_z(X_r/cos θ) cos θ)/2, error < 25 % as θ → 90°. (iv) Low-wind meander: the plume covers 360°; random-spread state C_m = √(2/π) q θ_s / (2π U_e σ_z(x_p)) (4.11) with U_e = (2σ_v² + U²)^½ (4.10), blended with the plume state by f_r = 2σ_v²/U_e² (4.12–4.13), so f_r → 1 as U → 0. (v) U is taken at the mean plume height by iteration (4.14–4.15). (vi) Validation: wind tunnel 1:150 six-lane highway and the Idaho Falls SF₆ tracer line (54 m, 1 m AGL): within a factor of two, little bias, four stability days.

**Barriers (pp. 89–94).** Solid barriers lift the effective release to about barrier height, form a recirculation cavity, raise TKE in a wake extending 10–20 H; downwind concentrations fall 15–50 % for 6–9 m barriers and the effect persists to ~50 H (300–450 m). Mixed-wake model (Schulte et al. 2014), Eq. 4.16: well-mixed to H then Gaussian above, with an entrainment factor f_m = f_c + (1 − f_c)(1 − e^(−x/L_s)), f_c = exp(−L_s/|L_MO|), L_s = 10H (Eqs. 4.17–4.18). Barrier-top shape, porous or catalytic surfaces and vegetation cover do no better than a plain 4 m wall.

**Consequences for us (directive 2, implemented in hh_linesource_weight.py v0.2).** (a) h₀ = 4 m added to σ_z; (b) the 89° cut is gone: exact integral at all angles, HV with the RLINE limit above 75°; (c) meander state blended by f_r, with σ_v = U·σ_θ from KSAV when a σ_θ column exists and a stated 0.5 m s⁻¹ floor otherwise; (d) barriers at 300–450 m reach cannot touch receptors at 1–6 km, so they are excluded by the chapter's own numbers; (e) U at plume mean height (4.14) is **not** implemented — our weight uses the 10 m wind, which overstates w by U(z̄)/U₁₀, a stability-dependent factor; recorded as an open assumption with the adjustment of DO §4 as the present guard. (f) Depressed roadways (pp. 94–98) remain owed; the I-516 cut near Woodville is the case that matters.

**Pre-registered reading for the remainder.** If the depressed-road model adds an initial σ_z or a lift comparable to barrier height, it changes wv–I-516 only within ~50 H of the cut and leaves the 600 m receptor weight within a factor the meander term already spans; if it changes the effective release height by more than 2σ_z at 600 m, Eq. 4.7 enters and wv's weight is recomputed.

## READING_NOTES add DH (2026-10-16, CEAR v1.0.27) — Schulte & Venkatram (2018) ch. 4, pp. 94–99: downwind-barrier refinements, upwind barrier, depressed roadways (text_lit/excerpts/schulte2018_p94-99.md, 9,962 chars; Table 4.1 and Fig. 4.11 are not in the text layer)

**Downwind barrier, third refinement (pp. 94–95).** Friction velocity behind the wall u*_w = u*(z₀w/z₀)^0.17 with z₀w = H/9 (4.19); L_w = L_MO (u*_w/u*)³ (4.20); surface concentration C_s = f_m C_max[e^(−p₁²) + e^(−p₂²)] with p₁,₂ = (H ∓ H_p)/√2 σ_z and H_p = H + σ_zB, the height of maximum concentration just behind the barrier (4.21–4.23).

**Upwind barrier (pp. 95–97).** Recirculation zone ~6 H long for a single barrier, 4 H when barriers stand on both sides; near-surface flow in the zone runs *toward* the upwind barrier (as in street canyons, Berkowicz 2000). Model: emissions inside the zone are moved to a line source on the upwind barrier at H/2 and dispersed with the infinite-line Eq. 4.24 (Eq. 4.6 with the elevation factor 4.7, U at effective centreline height); emissions outside the zone go direct. Combined with the mixed-wake downwind model it reproduces the Heist et al. (2009) wind tunnel (Ahangar et al. 2017).

**Depressed roadways (pp. 97–99).** Feeney et al. (1975): lead aerosol downwind of a depressed freeway lower than a road-level model predicts. Heist et al. (2009) wind tunnel: five configurations; at x = 30 m surface concentrations fell 66 % (6 m cut, vertical walls) to 82 % (6 m cut, 30° slopes, two 6 m barriers) relative to flat terrain; vertical walls make recirculation, sloped walls little. Model (4.25): σ_z = √(h₀² + σ_zF²), σ_zF = 0.57 α u* x / U(z̄), with α an empirical turbulence factor and h₀ an initial spread, both fitted per configuration (Table 4.1, not in the text layer) and both increasing with depth; "not enough data to suggest a general formula". The model underestimates aloft because the neutral profile is not Gaussian (ch. 3).

**Reading under the DG pre-registration.** The depressed-road effect is not only an initial spread (which dies out within ~50 H) but a growth-rate factor α on σ_z, which persists with x. For a receptor at 600 m (wv–I-516) a line-source weight scales roughly as 1/σ_z, so w falls by ~1/α along the depressed stretch; Table 4.1 is needed for α. Sensitivity set now: α ∈ [1, 2] → wv–I-516 weight between 1× and 0.5× the flat-terrain value. Since the verdicts are decided by signs and the T₁′ interval at wv–I-516 already touches zero, a factor ≤ 2 on the weight cannot turn NONE into DOSE; it can only move TIMING-ONLY to NONE. The elevation factor (4.7) is not triggered: no release height exceeds 2σ_z at 600 m.

**Owed.** Table 4.1 (α, h₀ by configuration) from the PDF's image layer; which I-516 segments are depressed (route geometry + OpenTopography tiles already pulled); emission factor per heavy vehicle (ch. 1) to turn H·w into µg m⁻³.

## READING_NOTES add DJ (2026-10-17, CEAR v1.0.27) — Venkatram, A., Snyder, M. G., Heist, D. K., Perry, S. G., Petersen, W. B., & Isakov, V. (2013). Re-formulation of plume spread for near-surface dispersion. *Atmospheric Environment, 77*, 846–855. Read from text_lit/excerpts/venkatram2013_ascii.md (pp. 1–8 of 10; §3.3 onward truncated by the connector).

**Problem (§1–2).** RLINE's development (Snyder et al. 2013) and the Idaho Falls SF₆ line-source tracer (Finn et al. 2010; 54 m line at 1 m, samplers 18–180 m, five 3-h tests: neutral, convective, slightly stable, stable) showed that the Prairie Grass-based spreads in AERMOD (Eq. 2 σ_z with the (1+0.7x/L)^{-1/3} stable and (1+0.0006(x/L)²)^{1/2} unstable branches; Eq. 3 σ_y = σ_v x/U (1+78X)^{-0.3}) underestimate stable and neutral concentrations and overestimate unstable ones; discrepancies trend with concentration (Fig. 3). Prairie Grass itself: SO₂ point release at 0.46 m, arcs at 50–800 m, 70 runs, u* and L from van Ulden (1978).

**Meander (§2, Eqs. 4–6), the source of our v0.2 blend.** H(x,y) = f_r/(2πr) + (1−f_r)/(√(2π)σ_y) e^{−y²/2σ_y²}; U_e = (2σ_v² + U(z̄)²)^{1/2}, minimum 2σ_v; f_r = 2σ_v²/U_e². They note the correction only works with measured σ_v — our KSAV one-minute σ_θ (9,737 of 20,472 hours covered in v0.2.1) is exactly that measurement.

**Reformulation (§3).** Start from the eddy-diffusivity mass-conservation equation (9) with power-law U(z) and K(z) (10–11); solution (12) with mean plume height z̄ and σ_z = f_z z̄ (16); the working equation is van Ulden's dz̄/dx = sB^s K(z̄)/(U(z̄) z̄) (18). With K = a u* z^n |L|^{1−n} (n = 1 neutral, 0 very stable, 3/2 very unstable), z̄ ∝ (u*/U(z̄)) x |L|^{1−n}, implicit because U is evaluated at z̄ (20–22, iterated). Results: σ_z = a u* x / U_e (neutral, 23); σ_z = a (u* x / U_e) [1 + b_s (u* x /(U_e |L|))^{2/3}]^{-1} (stable, 24); σ_z = a (u* x / U_e)[1 + b_u u* x/(U_e |L|)] (unstable, 26); fitted a = 0.57, b_s = 1.5, b_u = 0.5 on Prairie Grass + Idaho Falls (§3.3). Horizontal spread from Eckman (1994), dσ_y/dx = σ_v/Ū (27), giving σ_y = c σ_v σ_z/u* [1 + d σ_z/|L|]^{1−n} (29); c, d in the truncated part. Headline: spreads and the wind speed used are **coupled** and cannot be set independently; for ground-level source and receptor near the line, ground concentration ∝ 1/(σ_z U) is insensitive to the height at which U is taken.

**Checked natively against our Oath 2 (met/sigma_z_briggs_vs_vs2013_v1.csv).** Neutral, u*/U = 0.12 (urban roughness): VS2013 σ_z = 41 m at 600 m and 274 m at 4 km; Briggs urban D gives 77 m and 378 m — ratios 1.88 at 600 m, 1.46 at 3 km. That fails the 20 % criterion pre-registered in DI (i), so the weight gains a `--sigma vs2013` switch and Briggs and VS2013 run side by side (directive 9). The difference is not an error in either: Briggs urban curves fold in urban heat-island mixing; VS2013 is fitted to rural flat-terrain tracers. Which is closer to Savannah's west side (z₀ from NLCD in met/aersurface_z0_nlcd_v2.csv, heat-island weak) is an empirical question the two-way run answers through the dose test, not by assertion.

**Inputs the switch needs.** Hourly u* and L (hh_aermet_lite.py computes both from KSAV; store them hourly), σ_v (v0.2.1 join), U at z̄ by iteration (Eqs. 21–22) — the item left open in DG(e), now closable because the paper gives the iteration.

**Owed.** §3.3 fit statistics and the σ_y constants c, d (pp. 8–10); Table 1 of Schulte ch. 4 (α, h₀) remains owed.

## READING_NOTES add DK -- 2026-10-17 (CEAR v1.0.28)

**Object.** Foundation item (outstanding): traffic pattern -> residential pollution. Which tracer can carry a road signal to receptors at x_r = 0.6 km (wv), 1.04 km (hh), 3.4 km (og)?

**Source checked this turn (web).** UAV profiles beside elevated highways (Sustainability 12:1204, 2020): particle number spreads to ~100 m then declines; black carbon decays rapidly beyond ~50 m; PM mass varies far less with distance than PN or BC.

**Formal consequence.**
- (K1) Let l_k := e-folding distance of the road increment of tracer k. Delta c_k(x) = Delta c_k(0) exp(-x / l_k).
- (K2) l_BC, l_PN = O(10^2 m)  AND  x_r >= 600 m  =>  x_r / l_k >= 6  =>  Delta c_k(x_r) <= e^-6 Delta c_k(0) ~ 0.25 % (to be replaced by Karner 2010 values, Q-DK1).
- (K3) PM2.5 mass: road increment small relative to the regional term (Tab. covfit: l_s ~ 100 km)  =>  signal-to-noise at x_r is the binding quantity, not the sign of a slope.
- (K4) Hence the foundation Status "refuted" is admissible only if the test had power; otherwise the admissible form is "not detectable with PM2.5 at these distances". Rule: METHOD_NOTES DU s.5 (minimum detectable increment), set before any run.

**Pre-registered questions (grep seeds from hh_corpus_keyphrase.py, not chosen a priori).**
- Q-DK1 Karner, Eisinger & Niemeier 2010 (literature/2010 Near-roadway air quality...): distance to background by pollutant class; PM2.5 mass gradient present or absent.
- Q-DK2 HEI SR23 2022 (literature/...Special Report 23).txt): which TRAP surrogate (proximity, NO2, EC/BC, UFP) the panel rates with highest confidence for exposure contrast.
- Q-DK3 Zhu et al. 2002 (literature/2002 Study of ultrafine particles near a major highway with heavy-duty diesel traffic): UFP decay distance downwind of a diesel-heavy freeway; the I-516 analogue.
- Q-DK4 Hu et al. 2009 / 2013: pre-sunrise wide-area footprint (km-scale) -- the only regime in which l_k reaches x_r for hh and og.

**Compliance.** hh_reading_graph.py was not executed natively this turn: the text_lit .txt layers sit on TL's machine and several return as binary through the connector. The run block executes it with seeds from the key-phrase tool.

## READING_NOTES add DL -- 2026-10-17 (CEAR v1.0.28)

**1. hh_reading_graph.py v0.5.4, examined from source (the house tool, not a paper).**
- Graph: positive-PMI phrase co-occurrence within sentences; seeded (personalised) PageRank; ranking by lift := PR_seeded / PR_global, minlift 1.2; grep_ok := df_pages <= 0.25 AND n_sent >= 3.
- Units split on '=== p.N ==='  =>  the v0.1 key-phrase cache (form feeds) entered the graph as one page  =>  df_pages = 1 for every phrase  =>  nothing grep-eligible. Repaired by patch_kp_v02.
- Candidates: --auto terms file OR --terms list; seeds must occur in the text.  =>  pipeline: hh_corpus_keyphrase (document vocabulary, G2 against the corpus) -> --terms; SEEDPAT (project questions) intersected with that vocabulary -> --seed; lift ranks the seed neighbourhood in the experts' own phrasing; quotes are then pulled by PMI-edge distance from the seed.

**2. Weekly cycle as an exogenous traffic instrument (web).**
- Beijing, GAM with annual, monthly and weekly cycles plus non-linear meteorology: Saturday about -4 % PM2.5 and -3 % NO2 against weekdays; Sunday PM2.5 about +5 %, NO2 unchanged.
- Andalusia 2003-2008, 43 stations: weekend reductions mostly in NO, NO2, PM10 at urban stations; low or null at industrial and rural stations.
- UK lockdown: traffic's contribution to PM2.5 modest.
- Maryland I-95 near-road site, April 2020: passenger cars -60 %, combination-unit trucks only -8.6 %, single-unit -21 %.

**Consequences (implemented in hh_weekend_contrast.py v0.1).**
- (W1) A weekday-weekend contrast in the receptor-minus-Tybee excess identifies a freight-tracking component iff the heavy-class weekend drop is real at the counted stations  =>  r_H is measured from Drakewell, never assumed (trucks are the least elastic class).
- (W2) PM2.5 weekly effects are small and sign-unstable  =>  NO2 runs beside PM2.5; a PM2.5 NOT-DETECTED is interpreted against the NO2 row.
- (W3) Meteorology confounds the weekly cycle only through calendar alignment  =>  adjustment by month fixed effects + log wind speed, raw shown beside.

## READING_NOTES add DL -- 2026-10-17 (CEAR v1.0.28)

**1. hh_reading_graph.py v0.5.4, examined from source (the house tool, not a paper).**
- Graph: positive-PMI phrase co-occurrence within sentences; seeded (personalised) PageRank; ranking by lift := PR_seeded / PR_global, minlift 1.2; grep_ok := df_pages <= 0.25 AND n_sent >= 3.
- Units split on '=== p.N ==='  =>  the v0.1 key-phrase cache (form feeds) entered the graph as one page  =>  df_pages = 1 for every phrase  =>  nothing grep-eligible. Repaired by patch_kp_v02.
- Candidates: --auto terms file OR --terms list; seeds must occur in the text.  =>  pipeline: hh_corpus_keyphrase (document vocabulary, G2 against the corpus) -> --terms; SEEDPAT (project questions) intersected with that vocabulary -> --seed; lift ranks the seed neighbourhood in the experts' own phrasing; quotes are then pulled by PMI-edge distance from the seed.

**2. Weekly cycle as an exogenous traffic instrument (web).**
- Beijing, GAM with annual, monthly and weekly cycles plus non-linear meteorology: Saturday about -4 % PM2.5 and -3 % NO2 against weekdays; Sunday PM2.5 about +5 %, NO2 unchanged.
- Andalusia 2003-2008, 43 stations: weekend reductions mostly in NO, NO2, PM10 at urban stations; low or null at industrial and rural stations.
- UK lockdown: traffic's contribution to PM2.5 modest.
- Maryland I-95 near-road site, April 2020: passenger cars -60 %, combination-unit trucks only -8.6 %, single-unit -21 %.

**Consequences (implemented in hh_weekend_contrast.py v0.1).**
- (W1) A weekday-weekend contrast in the receptor-minus-Tybee excess identifies a freight-tracking component iff the heavy-class weekend drop is real at the counted stations  =>  r_H is measured from Drakewell, never assumed (trucks are the least elastic class).
- (W2) PM2.5 weekly effects are small and sign-unstable  =>  NO2 runs beside PM2.5; a PM2.5 NOT-DETECTED is interpreted against the NO2 row.
- (W3) Meteorology confounds the weekly cycle only through calendar alignment  =>  adjustment by month fixed effects + log wind speed, raw shown beside.

## READING_NOTES add DM -- 2026-10-17 (CEAR v1.0.28)

**1. Karner, Eisinger & Niemeier 2010 through hh_reading_graph (lit86a, seeded from the paper's own vocabulary).**
- Lift ranking: near-road 3.27, uf2 particle 2.60, background 2.56, distance 2.54; next tier distance-road, uf1, near-road concentrations, edge-of-road concentration, normalized, decay (lift ~1.0).
- Only 1 phrase grep-eligible: the paper has 11 pages, so any phrase on >= 3 pages exceeds maxdf 0.25.  =>  R7 (METHOD_NOTES DW s.5) for short documents.
- Pre-registered quote pull (next run, R7 settings): sentences joining {background, distance, decay} with {PM2.5, NOx, black carbon, UF2} -> the distance-to-background per pollutant class (Q-DK1).

**2. How the two-parameter rules are drawn in the literature (web).**
- Comparison regions for two-parameter problems: a post hoc hypothesis is judged by whether the confidence region lies inside the region the hypothesis defines.  =>  fig:femrecon (b) and fig:dosecone redrawn as planes whose decision rules are shaded regions.
- Eyeballing fallacy: overlap of two marginal intervals does not test their difference.  =>  v0.1 H_cal (receptor interval meets FEM interval) withdrawn; panel (a) descriptive.
- Forest plots with prediction intervals: the reference band belongs behind the estimates, drawn as a field, not a line.  =>  FEM interval as a cream band in fig:femrecon (a).

## READING_NOTES add DM -- 2026-10-17 (CEAR v1.0.28)

**1. Karner, Eisinger & Niemeier 2010 through hh_reading_graph (lit86a, seeded from the paper's own phrases).**
- 11 pages, 56 nodes, 665 PMI edges; seeded lift: near-road 3.27, uf2 particle 2.60, background 2.56, distance 2.54; local neighbours distance road, edge road, background concentration(s), normalized, decay.
- Only 1 phrase grep-eligible: df_pages <= 0.25 on an 11-page paper admits only phrases on <= 2 pages, so every core phrase fails.  =>  R7 (METHOD_NOTES DW s.4): papers below 30 pages run with --window 80 and --maxdf 0.75.
- Consequence for Q-DK1: the paper's centre of gravity is edge-normalised concentration against distance with background as the floor  =>  the figure grammar of our weekly-cycle result is distance on x, increment on y, background removed (fig:weekend follows it).

**2. Visual grammar of a decision (web).**
- Comparison regions (Biometrical Journal 2019): for two-parameter problems the evidence for a hypothesis is shown as whether the confidence region lies inside the region the hypothesis defines.  =>  fig:femrecon (b) draws S4 as quadrant membership of an interval cross; fig:dose_cone draws the D2 rule as zones of the (T1, T2) plane.
- Eyeballing fallacy (pheatplot note, 2025): overlap of marginal intervals is not a test of a difference.  =>  the v0.1 H_cal bar (receptor interval meets FEM interval) is withdrawn; panel (a) is descriptive.
- Forest plots with prediction intervals (random-effects meta-analysis note, 2012): estimate, interval and the range expected for a new unit are distinct marks.  =>  the PM2.5 panel of fig:weekend carries the detectability band (+-MDI) as a mark distinct from the interval.

## READING_NOTES add DO -- 2026-10-17 (CEAR v1.0.28)

**Karner, Eisinger & Niemeier 2010 under R7 (--window 80, --maxdf 0.75; tag trap86b).**
- Grep-eligible phrases: 1 of 56 (lit86a) -> 40 of 57 (trap86b). R7 does what it was written to do.
- Seed lift: near-road 4.31, distance 4.17, background 3.38. Local neighbours with lift > 1.05: near-road concentrations, distance road, pollutant concentrations, reach background (pp. 4, 5, 6, 8), decay background (pp. 1, 3, 4, 9), decay, background concentration.
- Strongest edges: decay -- decay background (PMI 1.99); pollutant concentrations -- decay background (1.98); ultra particles -- particles near (2.34).
- Reading: the paper's argument is organised around the distance at which each pollutant class 'reaches background' after an edge-normalised 'decay'. The two phrases 'reach background' and 'decay background' are the quote targets for Q-DK1 (distance to background by class; PM2.5 mass gradient present or absent). The run block pulls their sentences; the quotes enter the line-source panel next turn as the literature range for l_k.

## READING_NOTES add DP -- 2026-10-17 (CEAR v1.0.28)

**Karner, Eisinger & Niemeier 2010, sentences pulled on the trap86b seeds 'reach background' and 'decay background' (99 sentences; text_lit/excerpts/karner2010_background.md).**
- p.1: "almost all pollutants decay to background by 115-570 m from the edge of road" (edge normalisation); 160-570 m under background normalisation.
- p.1: three groups: rapid (>= 50 % drop by 150 m; CO, some UFP), "consistent decay or change over the entire distance range (e.g., benzene, nitrogen dioxide)", and "no trend with distance (e.g., particulate matter mass concentrations)".
- p.4 Table 1 (background normalised): NO2 edge multiplier 2.9, background at 380 m; NOX 1.8, 570 m; PM10 1.3, 176 m.
- p.5 Table 2 (edge normalised): NO2 42 % decrease, levels at 550 m; PM2.5 22 % decrease, background not reached within data (986 m).
- p.8: "nighttime or presunrise conditions can lengthen, to perhaps two or three thousand meters, the distance at which near-road pollutant concentrations decay to background".
- p.8: background values are biased low across studies, which lengthens estimated distances to background.

**Consequences (implemented in patch_v7100cf, fig:weekend caption).**
- (K5) Daytime NO2 from one road is at background by 0.38-0.55 km; og sits at 3.4 km and the TEMPO pixel spans kilometres  =>  the freight-specific weekly NO2 cycle is network-scale truck activity, not one counted road's plume. This agrees with the TEMPO field result (tab:field: near equals far around the terminal).
- (K6) PM2.5 mass has no distance trend in the synthesis  =>  the PM2.5 NOT-DETECTED weekly contrast is the expected result, not a power failure alone.
- (K7) Pre-sunrise footprints of 2-3 km bring og inside reach only at night  =>  a night-only weekly contrast (hours 03-07) is the next pre-registered split.

## READING_NOTES add DQ -- 2026-10-17 (CEAR v1.0.28)

**Wish list for links L3 and L4 (APA; from memory, verify on retrieval).**
- Train, K. E. (2009). *Discrete choice methods with simulation* (2nd ed.). Cambridge University Press.
- Ben-Akiva, M., & Lerman, S. R. (1985). *Discrete choice analysis: Theory and application to travel demand*. MIT Press.
- McFadden, D. (1974). Conditional logit analysis of qualitative choice behavior. In P. Zarembka (Ed.), *Frontiers in econometrics* (pp. 105-142). Academic Press.
- Holguin-Veras, J., Ozbay, K., Kornhauser, A., Brom, M. A., Iyer, S., Yushimito, W. F., Ukkusuri, S., Allen, B., & Silas, M. A. (2011). Overall impacts of off-hour delivery programs in New York City metropolitan area. *Transportation Research Record, 2238*, 68-76.
- Holguin-Veras, J. (2008). Necessary conditions for off-hour deliveries and the effectiveness of urban freight road pricing and alternative financial policies in competitive markets. *Transportation Research Part A, 42*(2), 392-413.
- Lane, H. M., Morello-Frosch, R., Marshall, J. D., & Apte, J. S. (2022). Historical redlining is associated with present-day air pollution disparities in U.S. cities. *Environmental Science & Technology Letters, 9*(4), 345-350.  NOTE: literature/2022 Historical redlining ... .pdf is a byte-identical copy of '2022 Global Endeavors ...' (both 378,895 bytes; identical key-phrase lists in lit86a), so the Lane et al. paper itself is not on hand.
- Nardone, A., Casey, J. A., Morello-Frosch, R., Mujahid, M., Balmes, J. R., & Thakur, N. (2020). Associations between historical residential redlining and current age-adjusted rates of emergency department visits due to asthma across eight cities in California. *The Lancet Planetary Health, 4*(1), e24-e31.
- Riebler, A., Sorbye, S. H., Simpson, D., & Rue, H. (2016). An intuitive Bayesian spatial model for disease mapping that accounts for scaling. *Statistical Methods in Medical Research, 25*(4), 1145-1165.
- Nelson, R. K., Winling, L., et al. (2023). *Mapping inequality: Redlining in New Deal America*. Digital Scholarship Lab, University of Richmond. (HOLC polygons for Savannah.)

**Why each:** L3 needs the logit and mixed-logit machinery (Train; Ben-Akiva and Lerman; McFadden) and the freight-timing evidence base for joint gain (Holguin-Veras); L4 needs the redlining-exposure and redlining-health associations (Lane; Nardone), the BYM2 prior (Riebler) and the HOLC polygons (Mapping Inequality).

## READING_NOTES add DR -- 2026-10-17 (CEAR v1.0.28)

No new text examined this turn; the turn was spent on private speech, judgements and log faults. Mirror scope for the next reading run, from TL's index (95,208 files, 58 GB, 28,946 online-only under Tim L's audio-textbooks!): the project-relevant roots are COMP/data science/research (5,904 files, 1,060 MB text-bearing, none online-only) and the Meteorological physics folder already transformed under text_lit/dbx_met. The default plan (7,853 files, 10.9 GB, 2,770 online-only) is dominated by Social work, psychology and statistics course folders and is narrowed before any mirror.

## READING_NOTES add DS -- 2026-10-17 (CEAR v1.0.28)

Texts read natively this turn (TL's variety pack): Dupont, Wood & Augustin (2022); Riebler, Sorbye, Simpson & Rue (2016); Rossi, Allenby & Misra (2024, 2nd ed.).

**Spatial+ (Dupont et al. 2022) -> L4.**
- Spatial confounding bias in a spatial model arises from smoothing, not from collinearity alone: without the smoothing penalty the spatial model's covariate estimate is unbiased.
- Spatial+ replaces the covariate x by its residual after a spatial smooth (thin plate spline) of x, keeps the spatial term in the response model, and so keeps the column space of the spatial model while decorrelating the covariate from the smooth; it extends to non-Gaussian responses through the PIRLS weights.
- Condition: the covariate must be spatially dependent but not fully spatial, and its effect linear.
- Consequence: in L4, HOLC grade and the freight-tracer exposure are spatial covariates; both enter as spatial+ residuals, and the condition is checked by the deviance a spatial smooth explains in each.

**BYM2 (Riebler et al. 2016) -> L4.**
- b = sigma (sqrt(1 - phi) v + sqrt(phi) u*), u* the ICAR effect scaled so its generalised variance is 1; phi is the share of variance that is spatially structured.
- PC priors: on sigma, P(sigma > U) = alpha (example U = 1, alpha = 0.01); on phi, P(phi < 0.5) = 2/3, which shrinks toward no spatial structure unless the data require it.
- Consequence: the four-community health model is BYM2 with these PC priors, the graph scaled before fitting, sum-to-zero per connected component.

**Hierarchical multinomial logit (Rossi, Allenby & Misra 2024) -> L3.**
- Random-coefficient logit with a normal (or mixture-of-normals) first stage; a sign constraint enters by reparametrising beta = -exp(beta*), and a standard diffuse prior on beta* induces a strongly informative prior piling mass near zero on beta, so their modified default prior (tighter, centred at a small value) is used instead.
- Consequence: in the L3 route-share model the travel-time coefficient is sign-constrained through beta_t = -exp(beta_t*), with the modified prior, and the implied prior on beta_t is drawn and shown before the fit.

## READING_NOTES add DT -- 2026-10-17 (CEAR v1.0.28)

Texts examined natively: Banerjee, Carlin & Gelfand, Hierarchical Modeling and Analysis for Spatial Data (TL's copy), Ch. 6.1 and App. A.2; Sahu, Bayesian Modelling of Spatio-Temporal Data with R (2022), Ch. 6.8 and 7.1; Nardone et al. (2020), figures only (text layer thin).

**Banerjee, Carlin & Gelfand.**
- Marginalise the spatial effect and, where possible, the regression coefficients before MCMC: the marginal covariance sigma^2 H + tau^2 I is better conditioned than sigma^2 H, and beta given the covariance parameters is drawn exactly afterwards (App. A.2.2, simultaneous-diagonalisation remark). -> hh_l1_joint.py samples only the six covariance parameters and draws beta by composition.
- Identifiability: for Matern-type covariances only the product of partial sill and decay is consistently estimable (Zhang 2004); recommendation: an informative prior (uniform over a stated interval) on the decay and a vague prior on the variance. -> c and A get bounded log-uniform priors; with three receptors the posterior of the interaction b is reported as weakly identified, not as a finding.
- Inverse-gamma variance priors with a small shape give near-improper posteriors; avoid. -> half-normal priors on sigma and tau.

**Sahu (2022).**
- Spatio-temporal models are built in three stages (data | process, parameters; process | parameters; parameters); a fully non-separable nT x nT covariance is avoided in practice by separability, at the cost of the interaction the data could reveal. Our n = 3 receptors keep the full Gneiting form tractable for NO2 (about 1,000 receptor-days); PM2.5 (about 2,100) is slower and runs with fewer iterations.
- Validation: RMSE, MAE, CRPS and 95 % coverage on held-out data, with K-fold or block hold-out; coverage far above 95 % is also a fault (intervals too wide). -> held-out weeks with the coverage band [0.90, 0.98] in the gate.

**Nardone et al. (2020).** Figures: age-adjusted asthma ED visit rate per 10,000 rises monotonically from HOLC grade A to D in each of eight California cities. Text not extractable here; the method section is needed (wish list) before L4's design copies it.

## READING_NOTES add DT -- 2026-10-17 (CEAR v1.0.28)

Texts examined natively: Banerjee, Carlin & Gelfand, Hierarchical Modeling and Analysis for Spatial Data (TL's copy), Ch. 6.1 and App. A.2; Sahu, Bayesian Modelling of Spatio-Temporal Data with R (2022), Ch. 6.8 and 7.1; Nardone et al. (2020), figures only (text layer thin).

**Banerjee, Carlin & Gelfand.**
- Marginalise the spatial effect and, where possible, the regression coefficients before MCMC: the marginal covariance sigma^2 H + tau^2 I is better conditioned than sigma^2 H, and beta given the covariance parameters is drawn exactly afterwards (App. A.2.2, simultaneous-diagonalisation remark). -> hh_l1_joint.py samples only the six covariance parameters and draws beta by composition.
- Identifiability: for Matern-type covariances only the product of partial sill and decay is consistently estimable (Zhang 2004); recommendation: an informative prior (uniform over a stated interval) on the decay and a vague prior on the variance. -> c and A get bounded log-uniform priors; with three receptors the posterior of the interaction b is reported as weakly identified, not as a finding.
- Inverse-gamma variance priors with a small shape give near-improper posteriors; avoid. -> half-normal priors on sigma and tau.

**Sahu (2022).**
- Spatio-temporal models are built in three stages (data | process, parameters; process | parameters; parameters); a fully non-separable nT x nT covariance is avoided in practice by separability, at the cost of the interaction the data could reveal. Our n = 3 receptors keep the full Gneiting form tractable for NO2 (about 1,000 receptor-days); PM2.5 (about 2,100) is slower and runs with fewer iterations.
- Validation: RMSE, MAE, CRPS and 95 % coverage on held-out data, with K-fold or block hold-out; coverage far above 95 % is also a fault (intervals too wide). -> held-out weeks with the coverage band [0.90, 0.98] in the gate.

**Nardone et al. (2020).** Figures: age-adjusted asthma ED visit rate per 10,000 rises monotonically from HOLC grade A to D in each of eight California cities. Text not extractable here; the method section is needed (wish list) before L4's design copies it.

## READING_NOTES add DU -- 2026-10-17 14:16 CDT (15:16 EDT) (CEAR v1.0.29)  [private]

### Gneiting (2002), JASA 97(458), 590-600 -- read for the L1 joint residual
Graph: hh_reading_graph.py v0.5.4 on a page-marked excerpt of the repo text layer (pp. 2, 3, 5, 7, 8), tag cov86a, run natively;
seeds "space-time interaction; full symmetry; separable model"; 33 nodes, 139 PMI edges. Top lift: full symmetry 4.01, separable model 3.53,
correlations 1.62, environmental 1.55, lags 1.40. Strongest edges: full symmetry--environmental; separable model--correlations;
lags--separable model; stationarity--residual field. --question "space-time interaction;full symmetry;separable model;correlations;environmental;lags".
Limit: excerpt, not the whole paper, so the global PageRank is the excerpt's; the sandbox node and edge tables were lost in a wipe,
so the run block reruns the graph on the excerpt and on the full text layer.

Quotes (radius = the edge's sentence window):
- Q-DU1 (p. 3, full symmetry--environmental): "The assumption (5) of full symmetry is often violated when environmental, atmospheric, or
  oceanographic data are influenced by dynamic processes such as prevailing winds or ocean currents."
- Q-DU2 (p. 5, separable model--correlations): "the case beta = 0 corresponds to a separable model, in which the spatial correlations
  for different values of the temporal lag u are proportional to each other."
- Q-DU3 (p. 5, validity): with tau >= beta d / 2 and tau >= d / 2 fixed, "the purely spatial covariance function and the purely temporal
  covariance function are independent of beta" -- beta is then interaction alone.
- Q-DU4 (p. 7, lags--separable model): "a meaningful distinction between separable and nonseparable covariance structures may not be
  feasible at higher lags."
- Q-DU5 (p. 7): square-root transform "to make the marginal distributions approximately normal", seasonal effect removed first.
- Q-DU6 (p. 2, stationarity--residual field): "Z(s;t) will denote a transformed variable or a residual field"; "stationarity in space
  and time needs to be assessed from case to case."

Method consequences (implemented this turn):
1. hh_l1_joint family C = sigma^2 psi^-1 exp(-c h psi^(-b/2)), psi = A|u|^(2 alpha) + 1, d = 2: tau = 1 >= b d/2 = b for b in [0,1],
   alpha in (0,1] -> valid (Gneiting eq. 14, gamma = 1/2). Kept.
2. Q-DU1 -> gate G6 (hh_l1_gate.py). Hourly PM2.5 kappa already shows lead-lag gaps 0.07-0.17 (5 of 6 pairs > 0.10); the daily gap is
   checked before the run; if > 0.10, b is reported as a range.
3. Q-DU4 -> b is identified from short lags only; with daily data and three receptors b stays a range (agrees with BCG).
4. Q-DU5, Q-DU6 -> gates G5 (skew of the standardised excess) and G7 (half-mean shift) before MCMC.

## READING_NOTES add DV -- 2026-10-17 17:40 CDT (18:40 EDT) (CEAR v1.0.29)  [private]

### Graph rerun failed on the file name, not on the text
graph_cov86b_stdout.txt: 'no whole-text file matches ... Space-Time Data.txt'. The repo name carries an en dash (Space–Time); the cmd line
carried a hyphen. Rerun with a glob (run block): text_lit\repo\literature\2002 Nonseparable*.txt.

### Reading carried into method this turn (from DT and DU, not new text)
- Banerjee, Carlin & Gelfand (2014), sec. 6.1.1.1, as recorded in DT: with few sites only the product sigma^2 c (variance times decay) is
  consistently estimable. The first NO2 run shows it: ESS lowest on sigma (93-126) and on A, the two scale parameters on the ridge.
  -> hh_l1_joint_v2 samples log(sigma^2 c).
- Gneiting (2002), Q-DU5: transform to approximate marginal normality before fitting a Gaussian space-time covariance (square root for
  wind). The NO2 excess can be negative, so Yeo-Johnson replaces the square root; lambda fitted on training rows.
- Gneiting (2002), Q-DU1: full symmetry. The daily gate G6 passed at 0.066 while hourly gaps were 0.07-0.17 -> the advective lead is
  sub-daily, so the fully symmetric family is admissible at the daily scale.

## READING_NOTES add DW -- 2026-10-17 18:44 CDT (19:44 EDT) (CEAR v1.0.29)  [private]

### Gneiting (2002), full text layer, graph cov86b (TL run)
12 pages, 50 nodes, 545 PMI edges, 33 grep-eligible. Top lift: full symmetry 6.33 (pp. 3, 4, 10), separable model 3.73,
fully symmetric 1.49, wind 1.33, symmetric 1.23, temporal lags 1.12, spatial correlations 1.11.
Strongest edges: symmetric--fully symmetric 2.74; spatial correlations--temporal lags 2.60; full symmetry--fully symmetric 2.54;
separable model--spatial correlations 2.48; interaction--interaction parameter 2.45.
--question "space-time interaction;full symmetry;separable model;fully symmetric;wind;symmetric".
Grep next (pages 10-11, the discussion): findstr /n /c:"fully symmetric" /c:"Lagrangian" /c:"prevailing" on the text layer, to quote the
non-symmetric (advected) extension in Gneiting's own words before the hourly model is written.

### What the full-text run changes
- The excerpt run (DU) and the full run agree on the hub: full symmetry is the assumption the paper itself flags. The daily gate G6 passed
  (0.066), so the daily L1 model may keep the symmetric family; an hourly model may not (gaps 0.07-0.17) and needs the Lagrangian form.
- 'wind' enters the seed neighbourhood (lift 1.33): in Gneiting's application the transform and the seasonal removal precede the
  covariance fit (Q-DU5). In v0.2 the Yeo-Johnson power came out 0.988, so for NO2 the transform step is near-identity and the tail must
  be modelled in the likelihood instead (hh_l1_joint_v3, t nugget).

## READING_NOTES add DX -- 2026-10-18 05:43 CDT (06:43 EDT) (CEAR v1.0.29)  [private]

### Likelihood-free Bayes for L1: what we hold and what we lack
No new corpus text read this turn (the reading graph was not run). The Bayesian bootstrap rests on two papers that are NOT in literature\ or the
Dropbox index; wish list (APA) for you and Gemini:
- Rubin, D. B. (1981). The Bayesian bootstrap. The Annals of Statistics, 9(1), 130-134. https://doi.org/10.1214/aos/1176345338
- Ferguson, T. S. (1973). A Bayesian analysis of some nonparametric problems. The Annals of Statistics, 1(2), 209-230. https://doi.org/10.1214/aos/1176342360
- Chipman, H. A., George, E. I., & McCulloch, R. E. (2010). BART: Bayesian additive regression trees. The Annals of Applied Statistics, 4(1), 266-298.
- Lyddon, S., Walker, S., & Holmes, C. C. (2018). Nonparametric learning from Bayesian models with randomized objective functions. Advances in
  Neural Information Processing Systems, 31.
Once they are in literature\, run the graph seeded "Bayesian bootstrap;Dirichlet process;posterior of a functional;exchangeable" and check
that the week-block construction matches Rubin's conditions (exchangeable units; posterior support on observed units only).

## READING_NOTES add DY -- 2026-10-18 10:42 CDT (11:42 EDT) (CEAR v1.0.29)  [private]

### Wish-list papers received (TL, attached): Rubin 1981, Ferguson 1973, Chipman et al. 2010, Hill et al. 2020 (BART review), Lyddon et al. 2018
Rubin (1981) came through as a scan without a text layer, so no quote is taken from it; run hh_pdf2txt (OCR) on it once it is in literature\.
The reading graph was not run this turn; the five PDFs need to be placed in literature\ and converted first (run block).

### Lyddon, Walker & Holmes (2018), NeurIPS 31 -- read from the attachment's text layer
- Q-DY1 (sec. 2.1): the conventional update "formally assumes that the model space contains the true data-generating mechanism. We will
  derive a posterior update under weaker assumptions."
- Q-DY2 (sec. 2.1): "Uncertainty in this unknown value theta_0 flows directly from uncertainty in F_0"; theta_0 = argmax_theta int log f_theta dF_0,
  the KL-minimising parameter, "regardless of whether F_0 is in the model space."
- Q-DY3 (sec. 2.2): mixture-of-Dirichlet-processes prior F ~ int DP(c, f_theta) pi(dtheta); posterior DP(c + n, (c f_theta + sum delta_xi) / (c + n));
  "the concentration parameter c is an effective sample size, governing the trust we have in f_theta". Footnote: "The MDP should not be
  confused with the Dirichlet process mixture model DPM."
- Q-DY4 (sec. 2.7): c = 0 recovers the weighted likelihood bootstrap; c -> infinity recovers standard Bayesian inference.

### Method consequences
1. hh_l1_bb.py is the c = 0 case: no trust in any centring model; its posterior lives only on observed weeks (BB3).
2. The GP models (v0.2, v0.3) are the c -> infinity case, and their failed coverage is the misspecification Lyddon et al. address.
3. Upgrade, pre-registered for after the BB run: the posterior bootstrap with the v0.3 GP posterior as centring model and c set by the
   prior variance of the weekday contrast (their Supplement A), so the GP's space-time structure regularises the week-block posterior
   while the data correct its cool-season misspecification. Rule unchanged (FREIGHT-LINKED on beta_H; TRAFFIC-LINKED on the sum).

## READING_NOTES add DZ -- 2026-10-18 10:59 CDT (11:59 EDT) (CEAR v1.0.29)  [private]

No new text was read this turn; the reading graph waits on the five wish-list PDFs being placed in literature\ and converted.
Carried-forward reading that shaped this turn's rule: Lyddon et al. (2018) Q-DY2 -- the bootstrap posterior is the posterior of the
KL-minimising (here: least-squares projection) parameter, so the BB coefficient on heavy volume is a projection coefficient; a
projection coefficient with a negatively signed correlated partner (cars) can owe its size to that partner, which is why the
one-class fit (hh_l1_bb_r11.py) stands beside the joint fit before the verdict is called class-robust.

## READING_NOTES add EA -- 2026-10-18 11:15 CDT (12:15 EDT) (CEAR v1.0.29)  [private]

No new corpus text this turn (the five wish-list PDFs are still to be placed in literature\ and converted).
Tooling reading, from the conda documentation and issue tracker (web): conda init writes an AutoRun value under
HKCU\Software\Microsoft\Command Processor for cmd.exe; a stale or recursive AutoRun is the documented cause of cmd windows that
flash or loop, and 'conda init --reverse' or 'reg delete ... /v AutoRun /f' removes it. Consequence: cear_shell.cmd activates geo by
PATH alone and never calls conda.exe.

## READING_NOTES add EB -- 2026-10-18 11:32 CDT (12:32 EDT) (CEAR v1.0.29)  [private]

No corpus text read this turn. Colour source for the link badge: bureaucratic-compliance-palettes.md (20 totems). The request to sample
the Harambee House emblem could not be met here: this session cannot open images, and the brand-asset page (brandfetch) refused the
fetch. The pick is therefore a palette colour chosen by a stated colour-theory rule (below), to be revisited once TL attaches a
screenshot of the Harambee House emblem.

## READING_NOTES add EC -- 2026-10-18 11:46 CDT (12:46 EDT) (CEAR v1.0.29)  [private]

No corpus text read this turn (graph still waits on the five wish-list PDFs in literature\). Web sources consulted for the data design:
- Mapping Inequality (University of Richmond DSL): Savannah's HOLC security map is the only one in the City Survey with an A-rated Black
  neighbourhood (city context page) -> grade and race must be crossed, never equated, in the between-group design.
- Cloud copy of the full polygon set (C. Boettiger, Source Cooperative, CC BY-NC-SA 4.0): GeoParquet, 2.65 MB, columns city, state, grade,
  label, residential, commercial, industrial; hh_between_within.py 'pull' reads it.
- Lane et al. (2022), the national NO2-by-grade result, is still missing from literature\ (the file under that name is a duplicate of the
  Global Endeavors paper). Wish list (APA): Lane, H. M., Morello-Frosch, R., Marshall, J. D., & Apte, J. S. (2022). Historical redlining is
  associated with present-day air pollution disparities in U.S. cities. Environmental Science & Technology Letters, 9(4), 345-350.

## READING_NOTES add ED -- 2026-10-18 12:03 CDT (13:03 EDT) (CEAR v1.0.29)  [private]

### Lane, Morello-Frosch, Marshall & Apte (2022), ES&T Letters 9:345-350 -- graph red86a, run natively (TL attached the PDF)
Text layer: page-marked excerpt of pp. 345-348 (text_lit/repo/literature/2022_lane_redlining_excerpt.txt; references omitted).
Seeds 'within grade; intraurban; population-weighted'; 50 nodes, 397 PMI edges, 36 grep-eligible.
Top lift: population-weighted 4.45, intraurban 4.39, population-weighted mean 1.81, city 1.41, higher 1.14, census 1.11, HOLC areas 1.08.
Strongest edges: spatially sharp--urban areas 2.08; levels higher--neighborhoods overall 2.08; population-weighted mean--population-weighted 1.79;
blocks--land-use regression 1.39; between grade--larger 1.39; railroads--sources 1.23.
--question "within grade;intraurban;population-weighted;higher;distributions;census;holc areas;gradients;redlining;intraurban disparities;levels".

Quotes (radius = the edge's sentence window):
- Q-ED1 (p.346, spatially sharp--urban areas): "Urban areas tend to exhibit spatially sharp NO2 gradients because primary traffic emissions are a
  major source of NO2. In contrast, PM2.5 varies more on a regional scale."
- Q-ED2 (p.347, population-weighted mean): "Our core results are expressed as population-weighted statistics ... we present adjusted statistics
  that hold constant for city-to-city differences ... the difference between census block levels and the corresponding urban PWM across all HOLC areas."
- Q-ED3 (p.347, levels higher--neighborhoods overall): "PWM NO2 levels are higher in D neighborhoods than overall in 80% of the 202 cities and lower
  in A neighborhoods than overall in 84% of cities."
- Q-ED4 (p.347, railroads--sources): "the portion of people living near railroads and primary roadways increases monotonically by HOLC grade";
  highways "were preferentially constructed through Black and brown communities."
- Q-ED5 (p.348, between grade--larger): "Most of the disparities we observe are within grade rather than between grade."

### Method consequences (implemented in hh_between_within_pw.py v0.2, beside v0.1)
1. Q-ED2 -> every group mean is population-weighted (block-group residents per km2); the Lane intraurban statistic I_g = PWM_g - PWM(mapped).
2. Q-ED3 -> the Savannah test is the city-level instance of Lane's 80% and 84% shares: is I_D > 0 and I_AB < 0 here?
3. Q-ED1 -> NO2, not PM2.5, is the between-group tracer (agrees with the class-robust NO2 bootstrap and the PM2.5 suppression flag);
   a 2-5 km satellite pixel blurs 'spatially sharp' gradients across 26 HOLC polygons, so a block-level surface is wanted beside TEMPO:
   CACES land-use regression NO2 (Kim et al. 2020) and Lane's extended data (figshare 10.6084/m9.figshare.19193243), which may already hold
   Savannah's PWM by grade.
4. Q-ED4 -> the adjusted form should add rail and industrial proximity (frs_freight_facilities_v1.csv, nei_so2_sources_v1.csv) beside the
   terminal and interstate distances; not yet implemented (next).
5. Q-ED5 -> the between-grade share of population-weighted variance is reported; Lane expects it to be the minority.

Wish list (APA):
- Kim, S.-Y., Bechle, M., Hankey, S., Sheppard, L., Szpiro, A. A., & Marshall, J. D. (2020). Concentrations of criteria pollutants in the
  contiguous U.S., 1979-2015: Role of prediction model parsimony in integrated empirical geographic regression. PLoS ONE, 15(2), e0228535.
- Lane, H. M., Morello-Frosch, R., Marshall, J. D., & Apte, J. S. (2022). Extended data files [Data set]. figshare. https://doi.org/10.6084/m9.figshare.19193243
- Demetillo, M. A. G., Harkins, C., McDonald, B. C., Chodrow, P. S., Sun, K., & Pusede, S. E. (2021). Space-based observational constraints on
  NO2 air pollution inequality from diesel traffic in major US cities. Geophysical Research Letters, 48(17), e2021GL094333.

## READING_NOTES add EE -- 2026-10-18 12:28 CDT (13:28 EDT) (CEAR v1.0.29)  [private]

### Demetillo, Harkins, McDonald, Chodrow, Sun & Pusede (2021), GRL 48:e2021GL094333 -- graph die86a, run natively (TL attached the PDF)
Text layer: page-marked excerpt (text_lit/repo/literature/2021_demetillo_diesel_no2_excerpt.txt). Seeds 'weekday-weekend; diesel; disparities';
26 nodes, 134 PMI edges. Lift: diesel 2.42, weekday-weekend 2.07, disparities 2.05, satellite 1.10, space time 1.09, inequalities 1.04.
Edges: summer--summertime, winter--decreases, disparities--satellite, atmospheric--variable, inequalities--gradients.
--question "weekday-weekend;diesel;disparities;satellite;space time;time;inequalities".
Quotes:
- Q-EE1 (p.3): "We define weekdays as Tuesdays to Fridays and weekends as Saturdays and Sundays ... We remove Mondays from our analysis" (carryover).
- Q-EE2 (p.2): results are discussed "seasonally, as the NO2 atmospheric lifetime is shorter in the summer, leading to greater co-location between
  NOx emission sources and NO2 columns."
- Q-EE3 (p.8): "a 62% reduction in summertime weekday on-road diesel emissions leads to a 37% decrease in disparities."
- Q-EE4 (p.6): weekend NO2 decreases are "larger in census tracts where residents are primarily people of color or have lower household incomes."
- Q-EE5 (p.7): "the coarser 0.04 degree columns give comparable weekday-weekend NO2 differences to the 0.01 degree product."
Method consequences (hh_diesel_disparity.py v0.1): Q-EE1 -> Tue-Fri vs Sat-Sun, Mondays dropped; Q-EE2 -> summer and winter apart;
Q-EE3 -> the estimand R = 1 - Delta_we / Delta_wd (diesel share of the HHEJ-city disparity); Q-EE5 -> the 0.02-degree TEMPO grid is fine for
weekday-weekend contrasts between neighbourhood groups, but not for 26 small HOLC polygons (graded on the Lane blocks instead).
Also read: Kim et al. (2020), the CACES surface behind the Lane block file; not graphed this turn.
## READING_NOTES add EF -- 2026-10-18 13:55 CDT (14:55 EDT) (CEAR v1.0.30)  [private]
### Lane et al. (2022) -- graph red86b on the page-marked excerpt (run natively, v1.0.30 turn 1)
Seeds 'within grade; between grade; segregation'; 40 nodes, 176 PMI edges. Lift: between grade 4.68, segregation 3.25, within grade 2.41.
Q-EF1 (p.348) "redistribute the populations ... to eliminate intraurban racial/ethnic segregation first between, and then within, HOLC
grades." Q-EF2 (p.348) between-grade removal "modest relative to removing within-grade segregation." Q-EF3 (p.347) "the HOLC areas
represent only a subset of the overall present-day urban footprint". Consequence: Identity K over A-D and over A-D plus N (implemented).
### Corpus state
Lane (2022) and Kim et al. (2020) PDFs were supplied to the other session and are not yet in literature/. The repo file
'2022 Historical redlining ... .pdf' is a copy of '2022 Global Endeavors ...' (text blob 17a2bfa) and should be replaced by the genuine PDF.
### Wish list (APA 7)
1. Place in literature/: Lane, H. M., Morello-Frosch, R., Marshall, J. D., & Apte, J. S. (2022). Environmental Science & Technology Letters,
   9(4), 345-350; Kim, S.-Y., et al. (2020). PLOS ONE, 15(2), e0228535.
2. Kitagawa, E. M. (1955). Components of a difference between two rates. Journal of the American Statistical Association, 50(272), 1168-1194.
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
## READING_NOTES add EH -- 2026-10-18 15:20 CDT (16:20 EDT) (CEAR v1.0.30, second session)  [private]
### Kitagawa (1955) -- graph kit86b, full text, seeds 'causal; association; standard population; residual'
Lift: standard population 4.52 (7 sentences), residual 4.47 (19 sentences). Top edge: components positive--difference crude 3.77.
Page marks: the pypdf page counter runs two ahead of the journal folio (my p.1186 shows folio 1184); folios below are corrected.
Q-EH1 (folio 1183) "nothing in the components technique justifies inferences as to causal relationships -- such inferences must be based
on knowledge outside the statistical technique itself; (2) a small Residual component may mask larger influences".
Q-EH2 (folio 1176) "the standard population must include a set of IJ-specific rates to be used as weights for the composition component".
Q-EH3 (folio 1177) a standard "having the average IJ-composition and the average IJ-specific rates of p and P does allocate the difference
between their crude rates into two major components" -- the averaged standard that makes Identity K exact.
Q-EH4 (folio 1188) worked example, San Francisco men: Combined IJ 47, Residual IJ 53 per cent of the crude difference.
Consequence for the TeX: the Status line of dr:redline (and any Das Gupta panel to come) is bound by Q-EH1 -- 'association', never
'cause'; the E3 exposure-error scenarios answer Q-EH1(2) by asking whether a small within term could be hiding under CACES error.
### Corpus state
TL's copy step for the two PDFs failed: they are chat attachments, not yet in Downloads. Save them from the chat first (the names in the
run block), then rerun hh_pdf2txt.py so lit_text_index_v1.csv indexes them; this turn's graphs ran on the sandbox conversion.
## READING_NOTES add EI -- 2026-10-18 16:50 CDT (17:50 EDT) (CEAR v1.0.30, second session)  [private]
### Das Gupta (1978) -- graph dec86b, full text, seeds 'three factors; four factors; computer program; standardized'
Lift: four factors 4.60 (pp. 105-106), standardized 3.70 (pp. 99, 100, 107), three factors 3.33 (pp. 104, 106). Top edge: results--the
order in 2.79. Grep list: insufficient numbers in the cells; narrow range; not like regression analysis.
Q-EI1 (p. 106) "because of nonavailability of data classified by more than four factors, or because of insufficient numbers in the cells
even if such data were available, consideration of formulas appropriate for five or more factors would largely be a matter of academic
interest."
Q-EI2 (p. 108) "the effects of the factors vary within a narrow range depending on how many and what factors are considered. On the
other hand, the rate effect shows a considerable amount of fluctuation".
Q-EI3 (p. 108) "Components analysis, therefore, is not like regression analysis where the addition of each independent variable to the
equation increasingly explains the variation in the dependent variable."
Consequences (rules for hh_dasgupta_decomp before its first real run, METHOD_NOTES EW): a cell-count floor, and the rate effect reported
with the number of factors beside it, never alone.
## READING_NOTES add EJ -- 2026-10-18 17:10 CDT (18:10 EDT) (CEAR v1.0.30, second session)  [private]
### Kitagawa (1955) -- graph kit86c (seeds 'indirect; expected number; per cent components; hidden forces'), then radial expansion
Folio-corrected text this time (p0 = 1166). The seeded graph alone gave an incomplete picture: the publisher's rights page (folio 1166,
Taylor and Francis boilerplate) dominated the top edges (content--accuracy 3.99, information--accuracy 3.88), and 'indirect' matched
'indirectly' there. Rule for hh_pdf2txt / strip list: drop any page whose text holds 'Taylor and Francis' or 'Downloaded by' before graphing.
Radial expansion (seed pages +-1, sentence windows of 220-260 characters) around the seeds that did land:
Q-EJ1 (folio 1183) "the components may be converted to per cent components, with the crude rate difference as the base ... two
qualifications should be kept in mind: (1) the components include the effects of hidden forces behind the factors ... (2) a small
Residual component may mask larger influences, in opposite directions".
Q-EJ2 (folio 1184) "If ... the difference between IJ-standardized rates is greater than the difference between the crude rates, Combined
IJ is negative. If all of the subcomponents have the same sign ... Residual IJ might be used as the base for per cent components".
Q-EJ3 (folio 1185) when the components do not "readily lend themselves to meaningful per cent components ... the components themselves
may be used without conversion to per cents".
Consequence for dr:redline and tab:lanescope: the 72 and 73 per cent within shares use the crude gap as base, which Q-EJ1 permits
because the CUA between and within terms share a sign; the ungraded stratum N has a negative between term (NO2 -0.708, PM2.5 -1.308), so
per-stratum shares are not to be converted (Q-EJ3) -- the stratum rows stay in ppb and micrograms per cubic metre. Rule written before
any caption edit to fig:lane_split (next caption pass).
## READING_NOTES add EK -- 2026-10-18 17:30 CDT (18:30 EDT) (CEAR v1.0.30, second session)  [private]
### Demetillo et al. (2021) -- graph die86b on text_lit/repo/literature/2021_demetillo_diesel_no2_excerpt.txt (6 pages, native)
Seeds 'lifetime; weekend; passenger vehicles; transition days'. Lift: transition days 11.6 (p. 3), passenger vehicles 11.6 (p. 6), lifetime
2.25 (pp. 2, 6, 7), weekend 2.02 (14 sentences). Top edges: lifetime--atmospheric 2.20; winter--lifetime 1.69; sources--space 2.20.
Radial expansion was not needed; the excerpt's six pages hold the formulation entire.
Q-EK1 (p. 3) "We define weekdays as Tuesdays to Fridays and weekends as Saturdays and Sundays. Monday and Saturday are considered
transition days as they are influenced by carryover of yesterday's NO2. We remove Mondays ... but keep Saturdays".
Q-EK2 (p. 2) "the NO2 atmospheric lifetime is shorter in the summer, leading to greater co-location between NOx emission sources and
NO2 columns than in the winter."
Q-EK3 (p. 6) "Heavy-duty diesel vehicles transport commercial goods and their emissions are substantially reduced on weekends; at the
same time, passenger vehicles and point source emissions exhibit much less weekday-weekend variability."
Q-EK4 (p. 7) summertime weekend NO2 decreases "50% larger in the highest quintile NO2 census tracts than the lowest quintile tracts".
Consequences. (a) Q-EK2 is the physical account of the L1 cool-season coverage shortfall that three GP forms failed on: in the cool
season the day's NO2 excess carries yesterday's emissions, so a same-day heavy term under-fits -- rule R13, METHOD_NOTES EY. (b) Q-EK3
matches the likelihood-free verdicts: NO2 excess follows the heavy class (FREIGHT-LINKED-BB) and PM2.5 the light class, the light class
having no weekend signature to lend NO2. (c) Q-EK1: hh_weekend_contrast and hh_diesel_disparity already drop Mondays; keep Saturdays as
weekend, as the paper does, and record that choice beside the weekend tables.
### Corpus state
The five Bayesian-nonparametric PDFs (Ferguson 1973, Rubin 1981, Chipman 2010, Hill 2020, Lyddon 2018) are in the Dropbox literature
folder (hh_pdf2txt indexed them under dbx_cear/literature) but the texts are not in the repo's text_lit, so the Lyddon graph waits on
TL pushing text_lit/dbx_cear/literature or copying the five PDFs into literature/.
## READING_NOTES add EL -- 2026-10-18 17:45 CDT (18:45 EDT) (CEAR v1.0.30, second session)  [private]
### Document self-audit -- graph self86a on cear_8903_prelim (v7.100cx, 65 pages), seeds 'redlining; route choice; dispersion; heavy-duty; Dirichlet'
Lift: redlining 16.9 (4 sentences, pp. 2, 46, 61, 62), heavy-duty 12.6 (pp. 63-64, bibliography only), Dirichlet 7.1 (3 sentences,
pp. 36, 47, 57), route choice 4.1 (9 sentences, pp. 1-3, 42, 43, 47), dispersion 3.6 (30 sentences, pp. 17-22 and on). Top edges:
kernel regression--bearing kernel 4.98; dispersion field--route adoption 3.72. Term counts in the text: bootstrap 44, dispersion 39,
Brampton 91, RLINE 11, redlin* 6, route choice 5, turn time 6, discrete choice 1, logit 1, Dirichlet 4, Kitagawa 0, Das Gupta 0.
Reading of the audit: the document is heaviest where the data are richest (wind, port sector, PM2.5 model) and thinnest where the thesis
is stated (redlining four sentences; route choice announced on pp. 1-3 and never modelled; heavy-duty diesel only in the bibliography).
The decomposition panel dr:redline cites neither Kitagawa (1955) nor Das Gupta (1978): bibitems and \\cite to add (patch cy).
### The five Bayesian-nonparametric PDFs: where they are
They are in the Dropbox treasure trove, not a wish list: hh_pdf2txt's 14:54 run wrote dbx_cear/literature/1973 Bayesian Analysis of Some
Nonparametric Problems (23 p), 1981 Bayesian bootstrap (5 p, 218 characters -- no text layer, OCR needed), 2010 BART (33 p), 2018
Nonparametric learning from Bayesian models with randomized objective functions (14 p), 2020 Bayesian additive regression trees review
(28 p). The texts exist locally under text_lit/dbx_cear/literature/ and are not in git. Drill: push that folder (or the five PDFs into
literature/) and OCR Rubin 1981 with hh_cloudconvert_ocr.py; then the Lyddon graph runs natively.
## READING_NOTES add EM -- 2026-10-18 18:15 CDT (19:15 EDT) (CEAR v1.0.30, second session)  [private]
### Document self-audit, second cut -- graph self86b on cear_8903_prelim (v7.100cx), seeds 'gate; turn time; vessel; appointment; AIS'
Top edges: teu--vessel 4.47; garden city terminal--road connector 4.00; gpa--turn time 3.75; berth--ocean terminal 3.86; pending--pending data
4.00. 'vessel' on pp. 31, 32, 43, 49, 58, 65 (calls by terminal and fiscal year, monthly TEU 2003-2026, correlated with SO2 above-limit
shares inside regimes); 'turn time' on pp. 2 and 6 only (the assignment-to-cycle sentence and the map's 'pending' legend); 'AIS' nowhere.
Reading: the document already treats GPA's public volume series as a gauge, but it has no vessel-movement record of its own; the NOAA AIS
feed is the untapped free source that would turn 'calls by fiscal year' into arrivals by day and hour (DATA_GRAB_CANDIDATES_v1).
### Corpus state
The four BNP texts are in TL's text_lit/dbx_cear/literature but the git add failed on one filename (the BART file is '2010 BART_ Bayesian
additive regression trees.txt', with an underscore); corrected add in the run block. Rubin 1981 needs OCR and CLOUDCONVERT_API_KEY is
not set in the window; set it for the session (never in a file) before hh_cloudconvert_ocr.py.
## READING_NOTES add EN -- 2026-10-18 18:45 CDT (19:45 EDT) (CEAR v1.0.30, second session)  [private]
### Six Bayesian-bootstrap papers (TL's bonus set, now in literature/) -- graph bb86a, native, seeds 'Dirichlet; exchangeable; observed values; posterior; weights'
Lift across the set: dirichlet 6.11 (9 sentences), posterior 3.84, dirichlet distribution 3.12, multinomial 2.62; top edges likelihood--bayes
rule 3.14, dirichlet--dirichlet distribution 2.96, beliefs--update beliefs 2.96. Radial grep on the seeds' pages:
Q-EN1 Rubin (1981, p. 1, OCR): the BB and the bootstrap rest on "somewhat peculiar model assumptions and the resulting inferences are
generally sensitive to these assumptions"; neither "should be applied without some consideration of the reasonableness" of them (OCR
corrected by hand from 'semewhal peculiar model wssumpions').
Q-EN2 Rubin (p. 3): the BB posterior puts probability "spread equally among the observed values" -- the BB3 caveat in our hh_l1_bb docstring,
in his words.
Q-EN3 Laird and Louis (1991? the file's authorship to be checked against its first page; it cites Hjort 1976 and Ferguson), p. 1-2: the BB
"uses a (non-degenerate) Dirichlet process prior for P" with "parameter aF0 ... a > 0 has interpretation as prior sample size", Rubin's BB being
the a -> 0 case; Section 6 'opening for empirical Bayes versions of the bootstrap'.
Q-EN4 Clyde and Lee (2001, p. 2): Rubin's prior prod omega_i^-1 with the multinomial likelihood "leads to a Dirichlet(1,...,1) distribution for
the posterior distribution of omega"; bagging is "a Bayesian analog" with omega drawn from the BB; Section 4.2 extends the BB to variable
selection.
Q-EN5 Carota (2009, p. 3-4): informative Dirichlet priors "embedding" two parametric variance models "without assuming the full parametric
model".
Q-EN6 Muliere and Secchi (1994, p. 2, 6): Efron's and Rubin's bootstraps are "first order equivalent from the predictive point of view" (Lo
1987).
Consequences (METHOD_NOTES FB): the prior-mass dial a with prior guess F0 is the same dial as Lyddon's c; implement it in hh_l1_bb v0.3 as
--prior-mass with F0 the third-form GP predictive, and grade only where the verdict holds across a in {0, 10, 50}. Carota's embedding is the
route for the seasonal-variance fourth form without committing to it.
### Rubin 1981 OCR, examined
The OCR'd PDF re-rasterised each page from 3904 x 6112 to about 650 x 1018 pixels, which is why it is unreadable to the eye; its text layer
is 16,828 characters with 17-26 per cent of words outside a lexicon built from the five companion papers ('Hayesian buustcap'). Two files
built natively and attached: 1981-Bayesian-bootstrap_searchable_v1.pdf (the original full-resolution page images with the OCR text as an
invisible layer, so it reads as the original and searches as the OCR) and 1981-Bayesian-bootstrap_ocr_QA_v1.pdf (left the original page,
right the OCR text with out-of-lexicon words in red). Copy both into literature/; the searchable one replaces the OCR output for reading.
## READING_NOTES add EO -- 2026-10-18 19:05 CDT (20:05 EDT) (CEAR v1.0.30, second session)  [private]
### Correction to EN
The 1991 bootstrapping paper is Hjort, N. L. (1991), Bayesian and empirical Bayesian bootstrapping, University of Oslo and Norwegian
Computing Centre, May 1991 -- not Laird and Louis. Q-EN3 is Hjort's. The text_lit slug keeps the old file name; the citation is corrected here.
### Hjort (1991) -- graph bb86b, seeds 'prior sample size; empirical Bayes; smooth functional; bias correction'
Top edges: empirical bayesian--bayes solutions 4.05; prior sample--sample size 3.87; empirical bayes--bayes solutions 3.76. Radial windows:
Q-EO1 (p. 3) "When the prior sample size parameter a goes to zero (corresponding in a certain sense to the case of a 'noninformative
nonparametric prior' for F) the BB becomes Efron's classic bootstrap."
Q-EO2 (p. 13) "In the best case one has m previous measurements X0_i that come from the same F as the new X_i's. Then one may use a = m
(indeed the 'prior sample size') and F0 equal to a smoothed empirical distribution or some fitted normal".
Q-EO3 (p. 14) "a frequentist inspired double bootstrap method for fitting a good weight a / (a + n) in the mixture a / (a + n) F0 + n / (a + n)
F_n was suggested in Hjort (1988)"; Section 6B: cross validation, and Rubin-Efron "as empirical Bayes solutions".
Q-EO4 (p. 10) a Bayesian bias correction of the BB percentile interval "is not concerned with frequentist coverage probabilities, but is a
simple way of repairing the BB estimate".
Consequence: R14's prior mass a need not be a fixed grid. Hjort gives two principled settings -- a = m when F0 comes from m earlier
measurements of the same kind, and a chosen by cross validation of the mixture weight a / (a + n). For L1 v0.3: F0 is the third-form GP
predictive fitted on the pre-period, m is the number of pre-period receptor-days, and a is fitted by leave-one-week-out predictive score;
the grid {0, a_cv, 2 a_cv} replaces {0, 10, 50} (METHOD_NOTES FC).
## READING_NOTES add ER -- 2026-10-18 20:15 CDT (21:15 EDT) (CEAR v1.0.30, second session)  [private]
### Muliere and Secchi (1994) -- graph bb86e, seeds 'predictive; exchangeable; Polya; first order'
Top edges: exchangeable--random variables 3.72; observed--observed values 3.54; predictive--point of view 3.25; first order--point of view 3.25.
Q-ER1 (p. 2) a generalisation of the BB "which takes into account prior opinions and has moreover the appealing property that the predictive
distribution for a future observation is not necessarily concentrated on the observed values" -- the remedy for Rubin's observed-support
limitation (Q-EN2), and the same device as Hjort's a F0 (EO): mass a on a prior guess spreads the predictive off the observed points.
Q-ER2 (p. 2, 6) Rubin's and Efron's bootstraps are "first order equivalent from the predictive point of view" (Lo 1987); the difference
between them is second order, so a verdict that flips between the two is a thin-data warning, not a method result.
Consequence for hh_opening_windows: the Gamma(1,1) week weights put all posterior mass on the observed weeks; the predictive for a future
quarter after an opening (what a planner asks) needs the a F0 extension of R14 with F0 the pre-period seasonal cycle -- rule written for
v0.2, not run.
## READING_NOTES add ET -- 2026-10-19 03:20 CDT (04:20 EDT) (CEAR v1.0.30, second session)  [private]
### Hjort (1991), section 6B -- graph bb86g, seeds 'double bootstrap; cross validation; training set; smoothed empirical'
Top edges: training set--empirical 3.12; dirichlet process--dirichlet 2.48.
Q-ET1 (p. 14) "the kind of schemes described above can be used on the basis of only the given data set, by dividing it into a small training
set and the remaining test set, or by some more elaborate cross validation strategy. A simple version of this is as follows: pick a data
points to constitute the training set, from which the nonparametric guess on F is F_a, the empirical c.d.f. for these."
Consequence, the operational form of R14's a_cv for L1 v0.3 and for hh_opening_windows v0.2: the pre-period is split by week into a
training set (the prior guess F0 = the pre-period seasonal cycle fitted on those weeks) and a test set; a is chosen to minimise the
leave-one-week-out predictive score of the mixture a / (a + n) F0 + n / (a + n) F_n on the test weeks. Hjort's own choice a = m (the
training size) is the default when the score is flat in a.
## READING_NOTES add ET -- 2026-10-19 03:20 CDT (04:20 EDT) (CEAR v1.0.30, second session)  [private]
### Hjort (1991), section 6B -- graph bb86g, seeds 'double bootstrap; cross validation; training set; smoothed empirical'
Top edges: training set--empirical 3.12; dirichlet process--dirichlet 2.48.
Q-ET1 (p. 14) "the kind of schemes described above can be used on the basis of only the given data set, by dividing it into a small training
set and the remaining test set, or by some more elaborate cross validation strategy. A simple version of this is as follows: pick a data
points to constitute the training set, from which the nonparametric guess on F is F_a, the empirical c.d.f. for these."
Consequence, the operational form of R14's a_cv for L1 v0.3 and for hh_opening_windows v0.2: the pre-period is split by week into a
training set (the prior guess F0 = the pre-period seasonal cycle fitted on those weeks) and a test set; a is chosen to minimise the
leave-one-week-out predictive score of the mixture a / (a + n) F0 + n / (a + n) F_n on the test weeks. Hjort's own choice a = m (the
training size) is the default when the score is flat in a.
## READING_NOTES add EU -- 2026-10-19 10:40 CDT (11:40 EDT) (CEAR v1.0.30, second session)  [private]
### NOAA documentation read in full (TL: 'make sure we are not digging into deprecated vessel and smoke datasets')
Sources: Marine Cadastre AIS FAQ, May 2026 (coast.noaa.gov/data/marinecadastre/ais/faq.pdf); Marine Cadastre Hub, Vessel Traffic page,
last updated 30 Sep 2026, point-data summary 18 Sep 2026; OSPO HMS page (format change notice of 19 July 2022); Liu et al. (2024),
'Is the smoke aloft? Caveats regarding the use of the Hazard Mapping System smoke product', Int. J. Wildland Fire 33(10); the
ocm-marinecadastre GitHub readme for 2024 tracks. Graph doc86a on the FAQ (seeds 'sentinel; AVIS; Class B; lag'): avis--digit 2.22,
antennas--land-based 2.62; the FAQ is a short text and the radial windows below are its substance.
### AIS -- not deprecated, but we are on the legacy packaging
Q-EU1 (Hub) "The data available in the table contains broadcast point data for U.S. coastal waters for calendar years 2009 through 2026";
"Data since 2015 are stored and distributed in comma-separated value (CSV) format, filtered to one minute, and formatted in Zstd-compressed,
daily files"; summary table: 2024 366 daily CSV.zst files, 2025 365, 2026 181 (January 1 to June 30), updated 18 September 2026.
Q-EU2 (Hub) "newly cleaned and analysis-ready 2024 AIS broadcast point data in GeoParquet format" on Azure, via the GitHub page; the
tracks readme: monthly GeoParquet, ZSTD, UTC, down-sampled to the minute, up to 1.78 GB per file, licence CC0.
Q-EU3 (FAQ p. 6) "Speed Over Ground sentinel value 102.3 indicates that SOG data are not available"; "Course Over Ground sentinel value
360.0 ... should be ignored".
Q-EU4 (FAQ p. 5) "above 999 are 4-digit AVIS service types"; "From 2015 through 2017, 4-digit AVIS codes were used directly"; "From 2018
through 2023 these codes were mapped to the best fit NMEA vessel type"; from 2024 AVID replaces AVIS and corrects 10 to 15 per cent of records.
Q-EU5 (FAQ p. 3) "Class B data are included, and the class designation is provided for each record after 2017"; "Many smaller vessels are
exempt from AIS carriage requirements"; anomalous propagation places signals beyond antenna range.
Q-EU6 (FAQ p. 7) delivery lag "approximately 145 to 165 days"; new data every 90 days; transit-count grids at 100 m; the Vessel Track
product's end time near a destination is the arrival estimate.
### HMS smoke -- one format change we were about to fall into
Q-EU7 (OSPO) upgrades "will take effect on 19 July 2022 ... changes to filename convention and data content"; smoke shapefile name
unchanged, "Density ... From: [5, 16, 21] ... To: [light, medium, heavy]"; historical records "will be regenerated"; the HMS2 test path
replaced the HMS path on that date.
Q-EU8 (Liu et al. 2024) "Starting from 2008, HMS smoke plumes are categorically labelled as 5, 16 and 27, which approximately correspond to
PM2.5 equivalents ... 5 [0-10] (light), 16 [10-21] (medium) and 27 [21-32] (heavy)"; "an update ... in 2022 removed this connection ...
opting for the text labels"; "large overestimates in HMS-derived smoke days and trends if we include light smoke plumes"; density
information lost for almost all 2009 polygons.
### Consequences (METHOD_NOTES FI)
AIS: switch the puller to the daily CSV.zst files once their URL is found (probe), extend to 2026-06-30, drop SOG 102.3 and COG 360, admit
the AVIS 4-digit cargo and tanker codes for 2015-2017, and take the cleaned 2024 GeoParquet when a Parquet reader is in the environment.
HMS: map numeric densities (patch_smokedays_v011), keep the Medium-or-Heavy rule, which Liu et al. support, and expect pre-2022 files from
mirrors to carry numbers.
## READING_NOTES add EV -- 2026-10-19 14:20 CDT (15:20 EDT) (CEAR v1.0.30, second session)  [private]
### Marine Cadastre Hub, vessel-traffic page (30 Sep 2026) -- graph doc86b, seeds 'AccessAIS; user-defined; GeoParquet; smaller than expected'
Top edges: user-defined--download 1.90; daily--compressed 1.90; files--daily 1.61.
Q-EV1 (p. 2) AccessAIS "enables users to download U.S. broadcast point vessel traffic data across user-defined geographies and time periods"
(FAQ: for requests under 2 GB; hosts the last five years).
Q-EV2 (p. 4) 2026: 181 daily CSV.zst files, 1 January to 30 June, 41.1 GB; 2025: 365 files, 81.5 GB; 2024: 366 files, 83.7 GB.
Q-EV3 (p. 4) "2018 and 2016 total annual file size is smaller than expected but the reason remains unknown" -- a coverage caveat for any
2016 vessel series beside the JDP Connector window.
Consequence: for our frame (about 0.4 x 0.7 degrees) the AccessAIS clip of 2024-01 to 2026-06 is well under 2 GB and is the shortest route to
the recent years, while the bulk daily CSV.zst files need the 'See File List' link that the page renders only in a browser (METHOD_NOTES FJ).
### The W4 result read against Liu et al. (2024) and the flags file
TL's flags file for the last chunk holds only words ('none' 76, 'Light' 44, 'Light,Medium' 4 over March 2024's 31 days x 4 sites), so the
archive serves the post-2022 text form and patch_smokedays_v011 changes nothing for 2022-2024; it stands as protection for any pre-2022
window. hms_smoke.py overwrites its flags file per call, so the dates x sites table in <HOME>\events is only the last month; hh_smoke_days
concatenated inside the run and met/smoke_days_v1.csv (47 days) is complete.
## READING_NOTES add EW -- 2026-10-19 14:30 CDT (15:30 EDT) (CEAR v1.0.30, second session)  [private]
### Liu, Panday, Caine, Kelp, Pendergrass and Mickley (2024), Is the smoke aloft? -- graph smk86a on the abstract (EarthArXiv v3; IJWF 33(10), WF23148)
Top edges: pm2.5--near-surface 1.30; days--trends 1.30; plumes--smoke plumes 1.01.
Q-EW1 "Outside of the western U.S. and Alaska, near-surface smoke PM2.5 within areas of HMS smoke plumes are low and almost indistinguishable
across density categories, likely indicating frequent smoke aloft."
Q-EW2 "HMS most closely reflects surface smoke in the Pacific and Mountain regions and Alaska when smoke days are defined using only heavy
plumes or both medium and heavy plumes."
Q-EW3 "large overestimates in HMS-derived smoke days and trends if we include light smoke plumes".
Consequence: Savannah is outside the West, so W4 (Medium or Heavy) is a weak surface proxy here by Q-EW1 -- it removes the days when smoke
was drawn overhead, not the days when smoke reached the monitor. The regional control W5 (y - r, with r a Southeast monitor in the same
background) is the stronger instrument for the 2022-2024 hump, since it removes whatever reached both monitors regardless of the drawn
polygons. W4 stays as a second check; the panel's rule line cites Q-EW1 for the ordering. Full paper to literature/ (wish list, APA):
Liu, T., Panday, F. M., Caine, M. C., Kelp, M., Pendergrass, D. C., & Mickley, L. J. (2024). Is the smoke aloft? Caveats regarding the use of
the Hazard Mapping System (HMS) smoke product as a proxy for surface smoke presence across the United States. International Journal of
Wildland Fire, 33(10), WF23148. https://doi.org/10.1071/WF23148
## READING_NOTES add EX -- 2026-10-19 14:40 CDT (15:40 EDT) (CEAR v1.0.30, second session)  [private]
### Hjort (1991), sections 2 and 4 -- graph bb86h, seeds 'bias correction; percentile interval; skewness; transformation'
Top edges: percentile--becomes efron 3.26; confidence interval--confidence intervals 3.43; classic--classic bootstrap 3.43.
Q-EX1 (p. 4) "it may be considered a bit annoying that the skewness of" the BB posterior and the true posterior differ (eq. 2.3) -- the BB
matches the first two moments, not the third.
Q-EX2 (p. 10) "the bias correction is not concerned with frequentist coverage probabilities, but is a simple way of repairing the BB estimate
of G_n so as to get the mean of h(theta(F)) straight"; (p. 11) "It should also be possible to construct a Bayesian skewness correction, cf.
(2.3), but this is not pursued here."
Q-EX3 (p. 22) "the distribution of F - F_{n,B} is typically skewed", so an asymmetric band can be preferable to the symmetric one.
Consequence: the opening-window posteriors for b and c are reported as quantile intervals (asymmetric) and the point as the median, which
the script already does; the second-moment match means the Pr thresholds are honest to second order and the skewness is unmodelled -- a
line for the Status wording when an interval is lopsided. No new code.
## READING_NOTES add EY -- 2026-10-19 14:50 CDT (15:50 EDT) (CEAR v1.0.30, second session)  [private]
### Muliere and Secchi (1994), section on Meeden's grid -- graph bb86i, seeds 'Polya urn; prior opinions; generalization; concentrated'
Top edges: values--observed values 2.93; point--random point 2.85; technique--bootstrap technique 2.69.
Q-EY1 (p. 16) "Meeden's resampling technique has the advantage of not forcing the future observation to be equal to one of the observed
values. Notice also that prior opinions are elicited by fixing a grid before the sample is chosen." Meeden holds the choice of grid matters
little "as long as there are no large subintervals" without observations.
Consequence: the predictive extension of the opening-window model (ER) can take Meeden's form -- a fixed grid of PM2.5 bins set before the
data are seen, with the BB mass spread over each bin -- as the simpler alternative to the a F0 mixture; both are rules for v0.2's
predictive, neither run.
## READING_NOTES add EZ -- 2026-10-19 15:00 CDT (16:00 EDT) (CEAR v1.0.30, second session)  [private]
### Hjort (1991), sections 7 and 9G -- graph bb86j, seeds 'two-sample; non-i.i.d.; regression; censored'
Top edges: semiparametric--semiparametric regression 3.87; rate--rate models 3.99.
Q-EZ1 (p. 14, section 7) the regression form puts a Dirichlet-process prior on the residual distribution F with centre Phi: "When a is
large then the distribution of F becomes concentrated in Phi, which gives us the familiar textbook normal regression model. This is
accordingly a Bayesian generalisation with built-in uncertainty about the residual distribution", with inference on "regression deciles
x'beta + sigma F^{-1}(j/10)" and "Pr{Y(x) <= y} = F((y - x'beta)/sigma)".
Q-EZ2 (p. 22, section 9G) "The BB method can be generalised to two-sample situations, and indeed to more general non-i.i.d. models, as
shown in Section 7"; the example estimates a difference of medians with F1 ~ Dir(a F1,0).
Consequence (TL's shower thought, METHOD_NOTES FN): Q-EZ1 is the exact form that answers 'our residuals are neither normal nor plain
Student-t': a residual law that is a Dirichlet process centred on Phi (or on the refit t) with prior mass a, so the normal and the refit-t
are the a -> infinity limits and the data pull F away from them where they fail. It is R14 restated for the L1 residuals rather than for
the design weights, and it is the written form for L1 v0.3's residual model. Q-EZ2 licenses the W5 differenced series as a two-sample
BB (receptor minus control) without a shared likelihood.
## READING_NOTES add FA -- 2026-10-19 16:40 CDT (17:40 EDT) (CEAR v1.0.31)  [private]
### Lyddon, Walker and Holmes (2018), Nonparametric learning from Bayesian models with randomized objective functions. NeurIPS 31. arXiv:1806.11544v2.
Graph lyd86a, native, on text_lit/dbx_cear/literature/2018 Nonparametric learning ... .txt (pp. 1-8 of the connector copy; the appendix and
supplement were truncated and are queued for radial expansion on the local run). Seeds: concentration parameter; posterior bootstrap;
misspecif; centering model; pseudo-sample; effective sample size. 78 nodes, 453 PMI edges; lift ordering: effective sample size 4.61,
posterior bootstrap 4.41, pseudo-sample 3.84, concentration parameter 3.46, centering model 3.04. Top edges: argmax expected--expected
utility 3.78; pseudo-sample--mixing posterior 3.08; predictive--posterior predictive 3.27. Stdout in graph_lyd86a_stdout.txt.
### Quotations with consequences (page numbers of the arXiv v2)
1. p. 1: "A concentration parameter, c, in the nonparametric prior quantifies trust in the baseline model ... c -> infinity recovers the
   standard model-based Bayesian update while c = 0 leads to a Bayesian bootstrap estimator." -- This is exactly the dial FN wrote as
   'a' for L1 v0.3; the letter changes to c to match the source. The two endpoints already in the repo (refit-t GP form; hh_l1_bb.py)
   are the c = infinity and c = 0 faces of one object.
2. p. 3, eq. (4): posterior F | theta, x ~ DP(c + n, c/(c + n) f_theta + 1/(c + n) sum delta_x_i); "The concentration parameter c is an
   effective sample size, governing the trust we have in f_theta." -- Rule C1: c is reported in days of receptor data, beside n, never
   as a bare number; c = n is the equal-trust point and joins the grid {0, c_cv, 2 c_cv, n}.
3. p. 5, Algorithm 1: draw theta^(i) from the mixing posterior; draw T pseudo-observations from f_theta^(i); weights ~ Dirichlet(1, ..., 1,
   c/T, ..., c/T); solve the randomly weighted objective. -- Rule C2: the mixing posterior is the refit-t GP posterior already fitted
   (hh_nu_select nu per site); pseudo-days are drawn per site and season; T = n per draw (the Dirichlet(1,...,1,c/T,...) form makes T a
   discretisation choice, not a model choice). The weights fall on week blocks, as in hh_l1_bb.py, with the pseudo-days forming their
   own blocks; the dependence rule of EN (two-week blocks when adjacent-week residual correlation > 0.2) is unchanged.
4. p. 5: aNPL -- stick-breaking Beta(1, c) terminated when the unaccounted mass times c/(c + n) falls below epsilon; "epsilon = 1e-4 and
   c = 1 only utilizes the centering model for n < 10,000." -- Rule C3: with n ~ 600 cool-season days per site, the model is not switched
   off by aNPL at any c we would entertain; the adaptive form is therefore not needed and the fixed-c grid stands.
5. p. 6, Theorem 1: "The posterior predictive of the MDP with c = 0 asymptotically dominates the standard Bayesian posterior predictive
   up to o(n^-1)." -- Consequence for the FN gap ('what does next quarter look like'): the MDP marginal (6) is itself a predictive --
   a mixture of the centering t-density and the empirical measure with weights c/(c + n) and n/(c + n). So the predictive that the pure
   BB lacked exists under c > 0 and is the quantity to score on held-out cool-season weeks (coverage >= 0.90, the test the three GP forms
   failed). The claim is predictive dominance in KL, not a correct residual law; statements about the law itself remain out of scope.
6. p. 7: "convex combinations of (randomly-weighted) empirical sufficient statistics and model sufficient statistics from the parametric
   posterior. The distribution of the random weights is governed by c and n only." -- Reading aid for the ND panel: the whole method is
   one convex combination; the derivation box for L1 v0.3 can be written as that single line plus the Dirichlet weights.
7. p. 2: WLB "provides an exact representation of uncertainty for the model parameters that minimize the Kullback-Leibler divergence ...
   regardless of model validity." -- The target of L1 under misspecification is the KL-nearest member of the heavy/light/wind/month
   family, which is what FREIGHT-LINKED-BB and TRAFFIC-LINKED-BB (EV) were already estimating; the wording of their Status lines may
   state 'KL-projection coefficients' without further hedging.
### Honest limits
The connector text stops at p. 8; the supplementary guidance on setting c (their Section 1) is unread, so c_cv by Hjort's cross-validation
(ET) remains our rule for the data-chosen point. No Lyddon appendix claim is used.
## READING_NOTES add FB -- 2026-10-19 17:20 CDT (18:20 EDT) (CEAR v1.0.31)  [private]
### Lyddon, Walker and Holmes (2018): full-text run lyd86b (TL, 14 pages, commit 1c6a477) checked against lyd86a (pp. 1-8, native)
Lift ordering holds on the full text: effective sample size 5.35 (4.61 on 8 pp.), centering model 2.93 (3.04), pseudo-sample 2.55 (3.84),
posterior bootstrap 2.53 (4.41), misspecif 1.79 (2.08). The two seeds whose lift fell most, pseudo-sample and posterior bootstrap, are the
ones the supplement (pp. 9-14) uses constantly, so their global PageRank rose and the lift ratio fell; the ordering, not the magnitude,
is what the FA quotations rest on, and it is unchanged. One node is new: 'dirichlet' on pp. 3, 5, 7, 10, 11, 12 -- the supplement's
stick-breaking and Dirichlet-weight derivations -- which is where rule C2 (weights on week blocks with pseudo-days as their own blocks)
should be checked against their Section 2 before L1 v0.3 runs; queued as the radial expansion for the next reading turn. Zero nodes are
grep-eligible at maxdf 0.25 because a 14-page paper has no phrase under a quarter of its pages; for papers (as against books) the grep
gate is read at --maxdf 0.6, a rule to add to hh_reading_graph v0.5.5 rather than to the notes.
## READING_NOTES add FC -- 2026-10-19 19:05 CDT (20:05 EDT) (CEAR v1.0.31)  [private]
### Ferguson, T. S. (1973). A Bayesian analysis of some nonparametric problems. Annals of Statistics 1(2), 209-230. Graph fer86a, native.
Prose extract of pp. 2-3 and 7-12 (the formula-garbled OCR lines dropped; the full txt is in text_lit for the local radial run). Seeds:
dirichlet process; parameter a; support; discrete; posterior; point mass; prior information; sample of size. 63 nodes, 359 PMI edges.
Lift: prior information 8.69 (one sentence, p. 3), posterior 3.53, discrete 2.99, point mass 2.52, sample of size 2.34, parameter a 1.99,
dirichlet process 1.79 (22 sentences, the hub). Stdout in graph_fer86a_stdout.txt.
### Quotations with consequences
1. p. 2, properties (I) and (II): "The support of the prior distribution should be large" and "Posterior distributions ... should be
   manageable analytically. These properties are antagonistic." -- The L1 v0.3 design sits exactly on this trade: the refit-t GP is (II)
   without (I); the BB is (I) without a predictive; the Lyddon MDP (FA) buys (I) at the price of one extra parameter c.
2. p. 2, main theorem: posterior of P given X_1..X_n is Dirichlet with parameter a + sum of point masses. -- With a = c f_theta this is
   literally Lyddon's eq. (4); rule C1's reading of c as an effective sample size is Ferguson's a(whole space) and needs no new argument.
3. p. 3: "P chosen by a Dirichlet process is discrete with probability one ... we expect eventually to see one observation exactly equal
   to another." -- Consequence for the residual-law question in FN: the DP residual model gives a predictive but never a density; the
   cool-season coverage test (>= 0.90 on held-out weeks) is therefore the right criterion and a density-based one (KS, Jarque-Bera) is not.
4. p. 8, Proposition 1 and its warning: a and P share expectations, E P(A) = a(A) over a(whole), yet "a and P may be mutually singular."
   -- The centering t density tells us where mass sits on average, not what any posterior draw looks like; the TeX wording for L1 v0.3
   must say 'centred on' and never 'distributed as'.
5. p. 9, Proposition 3 and the support remark: the support contains every Q absolutely continuous with respect to a, and nothing else.
   -- Rule C4 (new): the centering t must have support on the whole real line for residuals (it does); a bounded centering, had we used a
   Beta on a clipped range, would have excluded every excess beyond the clip from the posterior's support.
6. pp. 11-12, the gamma-increment construction: P = sum_j P_j delta_{V_j} with normalised jumps and V_j iid Q. -- This is the
   stick-breaking that Lyddon's aNPL truncates; with c small the first few jumps hold almost all the mass, which is why the pure BB
   (c = 0) reweights observed weeks and nothing else. One sentence for the derivation box, beside Lyddon quotation 6.
### Honest limits
Only prose was graphed; Section 5 (the two-sample Mann-Whitney and the quantile sign test, pp. 13-22) was beyond the connector copy and is
the next radial expansion, because its two-sample form is the shape of the heavy-against-light contrast.
## READING_NOTES add FD -- 2026-10-19 20:10 CDT (21:10 EDT) (CEAR v1.0.31)  [private]
### Chipman, George and McCulloch (2010). BART: Bayesian additive regression trees. Annals of Applied Statistics 4(1), 266-298. Graph bart86a, native.
Prose extract pp. 1-11 (Sections 1-3.2; the connector copy stops at the partial-dependence definition). Seeds: regularization prior;
weak learner; partial dependence; variable selection; backfitting; interaction effect; shrinkage; default. 63 nodes, 333 PMI edges.
Lift: weak learner 4.73, default 4.26, variable selection 4.25, shrinkage 3.67, partial dependence 3.25, interaction effect 3.19,
backfitting 1.72, regularization prior 1.70 (the hub, with 'trees' at 27 sentences). Stdout in graph_bart86a_stdout.txt.
### Quotations with consequences (for the queued BART run on met\l1_design_no2_v1.csv and the PM2.5 twin)
1. p. 2: "BART is not equivalent to posterior averaging of single tree fits of the entire function f." -- The verdict machinery must read
   BART's draws as draws of one sum, not as a model average; Pr(effect > 0) is taken on the posterior of the partial-dependence
   difference, never on per-tree splits.
2. p. 4: terminal-node parameters are main effects when a tree uses one input and interaction effects when it uses more -- "the
   sum-of-trees model can incorporate both." -- This is the instrument for the heavy x wind x season interactions that the BB (linear in
   its columns) cannot see; rule B1: the BART run reports inclusion frequency for heavy, light, wind, month and their pairs.
3. p. 4: "we sacrifice Bayesian coherence by using the data to calibrate our priors, [so that] our priors are not in severe conflict
   with the data." -- Stated beside the result as an assumption (directive 22), with the Y range used for the mu prior written down.
4. p. 6: alpha 0.95, beta 2 give prior mass 0.05, 0.55, 0.28, 0.09, 0.03 on 1-5 terminal nodes; p. 7: k = 2, sigma prior (nu, q) =
   (3, 0.90); p. 8: m = 200 and "it seems only important to avoid choosing m too small." -- Rule B2: the defaults are the first run;
   k in {1, 2, 3} and m in {50, 200} as the sensitivity grid; a verdict stands only if it holds across the grid (same device as the
   c-grid of FA).
5. p. 10: "restarts of the backfitting MCMC algorithm give remarkably similar results ... we run one long chain." -- Rule B3: two
   chains anyway, and the verdict is read from both; a disagreement is reported as unresolved.
6. p. 11: intervals "widening at x values far from the data" and the partial-dependence function as the marginal-effect summary. -- The
   heavy-class effect is reported as the partial dependence at the 25th and 75th percentiles of heavy count, with its interval; that is
   the quantity the FREIGHT-LINKED verdict of EV is restated on when BART runs.
### Honest limits
Sections 4-8 (probit BART, the 42-dataset bake-off, timing) unread; the probit form matters only if a threshold-exceedance outcome is
ever modelled, which the current design does not.
## READING_NOTES FY -- 2026-10-20 (CEAR v1.0.32, turn 1) -- AIS reporting physics, EPA time-in-mode, AQS daily-summary multiplicity

Scope disclosure. Three primary sources were retrieved this turn and combined into one four-page corpus
(text_lit/repo/ais_aqs_sources_2026-10-20.txt); hh_reading_graph.py v0.5.4 ran natively on it (tag ais86a), then v0.5.5
after patch_graph_v055.py (graph_ais86b_stdout.txt). The corpus is a transcription of the retrieved pages, not the full documents; page
numbers are corpus pages. No book in text_lit/dbx_met was opened this turn.

Sources (APA).
U.S. Coast Guard Navigation Center. (n.d.). *Class A AIS position report (Messages 1, 2, and 3)*. https://www.navcen.uscg.gov/ais-class-a-reports
U.S. Environmental Protection Agency. (2022, April). *Port emissions inventory guidance: Methodologies for estimating port-related and goods movement mobile source emissions* (EPA-420-B-22-011). https://www.epa.gov/state-and-local-transportation/port-emissions-inventory-guidance
U.S. Environmental Protection Agency. (n.d.). *Air Quality System (AQS) API, version 2: Daily summary data*. https://aqs.epa.gov/aqsweb/documents/data_api.html

Graph (ais86b, seeded on at anchor; underway; navigational status; hotelling; transit mode; pollutant standard; sample duration).
37 nodes, 79 PMI edges, 25 grep-eligible. Lift order: transit mode 10.1, hotelling 4.3, navigational status 2.6, underway 2.1, mode 1.7,
moored 1.5 (given), vessel 1.3, anchor 1.3. Top edge: moored--navigational status (PMI 2.16), then daily summary--daily, position
report--mmsi. The grep set the graph offers: "mode; vessel; ocean-going; moored; anchor; engine".

Quotations at graph distance (corpus page in brackets).
Q1 [1] "every 2 to 10 seconds while underway, and every 3 minutes while at anchor" -- the message-density ratio between modes is
   between 18 and 90; a row count is a transit-weighted measure, never a time measure.
Q2 [1] "1 = at anchor ... 5 = moored ... 15 = undefined = default" and "1 023 = not available" for speed over ground -- the status field
   separates the two hotelling sub-modes the EPA guidance distinguishes (berth against anchorage); a missing speed is a code, not a zero.
Q3 [3] "defining ocean-going vessel transit mode as speeds greater than 1 knot (instead of 3 knots)" -- the threshold our v0.1 used
   (0.5 kn) sits below the guidance; v0.2 adopts 1 kn and prints the mode split so the sensitivity can be run.
Q4 [3] activity is "time in mode" by operating mode (transit, maneuvering, hotelling at berth, hotelling at anchorage) -- the exposure
   variable the inventory literature uses is vessel-hours per mode, which is what hh_ais_bulk_v02 now produces.
Q5 [4] "may include more than one entry per monitor. There may be multiple entries for different (1) sample durations, (2) pollutant
   standards" -- the 696 rows of 2023 at 1002 (poc 3) are two pollutant standards per day; the v0.1.1 join doubled the sample.

What the reading changed (implemented this turn, see METHOD_NOTES FY): U1-U3 in hh_ais_bulk_v02.py; J1-J4 in hh_ais_pm_2023_v02.py;
v0.5.5 of the graph (a seed is never dropped as boilerplate; witness: 'navigational status' was dropped in ais86a and kept in ais86b).

Reading queue delta. Still owed and not opened this turn: the EPA guidance PDF itself (Section 3, Table 3.11 and the hotelling
load tables) for the maneuvering-mode speed band and the auxiliary-engine load factors; a vessel-emission dispersion source on the
plume rise of hotelling stacks (the SO2 vessel line in tab:vesselso2 needs the stack term before any hotelling coefficient is
interpreted as dose).
## READING_NOTES GA -- 2026-10-20 (CEAR v1.0.32, turn 3) -- port-call extraction from AIS contacts (Iphar et al. 2024) and the radius tool

Source (APA). Iphar, C., Le Berre, I., Sahuquet, M., Napoli, A., & Foulquier, E. (2024). Port calls and vessel trajectory dataset in the
Caribbean with accurate port quays survey. *Data in Brief, 55*, 110617. https://doi.org/10.1016/j.dib.2024.110617
Companion method paper, wish list: Iphar, C., Le Berre, I., Napoli, A., & Foulquier, E. (2024). Port call extraction from maritime navigation
data for port activity estimation. *Ocean Engineering, 293*, 116771. https://doi.org/10.1016/j.oceaneng.2024.116771

Scope disclosure. Three paragraphs transcribed from the open-access data paper (text_lit/repo/iphar2024_portcalls_excerpt.txt). The graph
and the new radius tool were not run on it in the sandbox (the sandbox was wiped between turns); the cmd block for this turn runs both locally
with tag ipr86a, seeds "port call; berth; navigational status; hotelling". The radius tool's own selftest ran natively (fixture: two
seeds, five edges, two filler paragraphs excluded, coverage 4/4).

What the paper gives our method (quotes at paragraph grain, corpus page in brackets).
Q1 [1] a port call is an interval (ts_start, ts_end) with nb_mes messages inside and time_bef / time_aft gaps outside, and a credibility
   conf for the duration -- our hotelling vessel-hour is the hourly discretisation of this interval; a dwell truncated at the day boundary
   (v0.1 note, 2026-10-20 09:55) is the time_aft gap problem, and conf is the honest way to grade a truncated dwell rather than drop it.
Q2 [2] berths are clusters of stopped positions, and a vessel type can be inferred from the berth when the share of known-type calls at that
   berth exceeds 0.9 -- for us: cluster the stopped (hotel-mode) positions inside the frame; the Garden City terminal cluster is hotelling at
   berth, the Tybee Roads cluster is hotelling at anchorage; the EPA guidance splits the hotelling load between them, and the SO2 vessel line
   (tab:vesselso2) should be fitted on the berth cluster, which is the one upwind of the west-side receptors under the port sector.
Q3 [3] satellite AIS lacks an emission timestamp and the reception timestamp is appended -- NOAA MarineCadastre is terrestrial and
   BaseDateTime is the received UTC second; the hour-0 question (J4) is a receiver-file question, not a vessel question.

Radius tool (hh_reading_radius.py v0.1), the directive's expansion of the graph: seeded PageRank selects the neighbourhood, Dijkstra over
edge length 1 / PMI sets the distance, radius = twice the median edge length unless given, paragraphs are the unit, chosen greedily by
radius phrases covered and widened to neighbours that add a phrase. Output is a Markdown file of whole paragraphs with page, hits and
distances, which is what the READING_NOTES quote from next turn onward.
## READING_NOTES GB -- 2026-10-20 (CEAR v1.0.32, turn 4) -- the data as text: what week 1 of vessel-hours says against NAVCEN and MarineCadastre

Scope disclosure. No new document this turn; the reading is the week-1 vessel-hour table (met/ais_vh_hourly_2023_v2.csv, 7 files, 16,232
vessel-hours) against two sources already in the corpus (NAVCEN Class A intervals; the MarineCadastre dictionary excerpt the other session
added as text_lit/repo/marinecadastre_dictionary_2026-10-20.txt). The radius outputs radius_ais86c and radius_ipr86a landed in the repo
through TL's pushdoc; their Markdown files are under text_lit/graph and are the quotation source for GC onward (the sandbox cannot reach
them this turn; nothing is quoted from them here).

What the table confirms (arithmetic witnesses in ais_week1_gate_stdout.txt).
W1 hotelling cargo vessels report at 18.8 msgs per vessel-hour = one report every 3.19 min, the NAVCEN at-anchor interval; the mode
   assignment therefore agrees with the transponder's own behaviour, independently of the SOG threshold.
W2 transit cargo vessels report at ~47 msgs per vessel-hour, not 360-1800: MarineCadastre keeps one record per vessel per minute, so the
   raw 2-10 s rate is capped at 60 and part-hour presence lowers it further. U1's direction stands (counts are not time) but its magnitude
   in METHOD_NOTES FY (18-90x) is corrected to about 2.5x for these files.
W3 the hour-0 share of vessel-hours is 0.0421 [0.0391, 0.0453]; the v0.1 'hour-0 dip' was an artefact of counting messages at the
   file boundary (the first minute of a file has no prior record to cap against), not of vessel presence.
W4 the frame's hotelling fleet is dominated by class 'other' (55-67 vessel-hours per hour), then tugtow (14-17), then cargo (2-9),
   tanker (0-1), passenger (2-4). 'other' is VesselType blank or 0 and includes pleasure craft and fishing boats moored in the Wilmington
   and Thunderbolt marinas inside the frame; it is not a port-emission class and stays out of the PM link unless the Iphar berth
   inference (GA Q2) reassigns part of it.

Reading queue delta. Unchanged from GA plus: the MarineCadastre data dictionary in full (the record-per-minute rule, the Status coding,
and the TransceiverClass field) before any claim about hotelling at berth versus anchorage is written.
## READING_NOTES GC -- 2026-10-20 (CEAR v1.0.32, turn 5) -- first quotations from the radius tool; what its first two runs taught about itself

Source. The two radius outputs TL attached (ais_aqs_sources__ais86c_radius_v1.md, radius 1.697, 2 paragraphs, coverage 8/8;
iphar2024_portcalls_excerpt__ipr86a_radius_v1.md, radius 4.119, 1 paragraph, coverage 5/6) and their phrase tables.

Quotations at paragraph grain (the unit the directive asks for).
Q1 ais86c p.1 para 1 (hits: navigational status; underway; moored; anchor; vessel): "The navigational status field separates under way
   using engine from at anchor and from moored; speed over ground alone cannot separate at anchor from moored, and a missing speed over
   ground is not a zero speed over ground." -- this is the paragraph behind U3 and behind the berth-against-anchorage split (GA B1).
Q2 ais86c p.3 para 1 (hits: hotelling; transit mode; anchor; mode; vessel): "Ocean-going vessel activity is accounted by operating mode;
   the operating modes are transit, maneuvering and hotelling, and hotelling splits into hotelling at berth and hotelling at anchorage.
   Time in mode is the activity measure." -- maneuvering is the mode v0.2 does not carry; a vessel below 1 kn that is neither anchored nor
   moored (status 0 with SOG <= 1) is counted as hotel today; next patch adds 'maneuver' = status 0 and SOG in (0, 1].
Q3 ipr86a p.2 para 1 (hits: berth; berths; cluster): "since similar vessels tend to stop at similar locations, if all or nearly all port
   calls registered in a place are from one specific vessel type, the type of the other vessels calling at the exact same quay or wharf
   is assumed; only cases for which the share of known calls belonging to the same type is over 0.9 are kept." -- the rule for moving
   part of class 'other' at the Garden City berths into cargo (GB W4).

What the runs taught about the tool (both fixed in patch_radius_v011, R6-R7). Seeds merged as twins vanished from the seed list (seven
given, four used in ais86c; 'port call' lost in ipr86a); local words 'been' and 'identified' entered the radius with lift 1.5 because a
two-paragraph corpus makes every co-located word look associated. Radius 4.119 in ipr86a is the median-edge rule on a five-edge graph:
on a corpus that small the radius is not informative and the tool should be run on the full paper, which is the next acquisition.

Queue. Iphar et al. (2024) Ocean Engineering method paper (APA in GA) for the port-call interval algorithm; MarineCadastre data dictionary
(the other session's excerpt is in text_lit/repo) for the Status and TransceiverClass fields; EPA 2022 Section 3 for the maneuvering band.
## READING_NOTES GD -- 2026-10-20 (CEAR v1.0.32, turn 6) -- the radius tool at v0.1.1, and the knowledge base TL asked for

Honest answer to "have you kept reading every turn": turns 1, 3 and 5 opened new text (NAVCEN and EPA and AQS; Iphar 2024; the radius
paragraphs); turns 2 and 4 did not open new literature -- they decided gates on the project's own data and I said so in GB. This turn opens
no new full text either: the academic connectors in this session expose no search tool I can call, and open web search returned nothing of
standing on Bayesian freight choice or Bayesian EJ. What this turn adds is the APA list those connectors are for (REFERENCES_TO_GET_addendum_
2026-10-20.md), grouped by the method gap each title closes, so TL and Gemini can retrieve them and the graph can run on real pages.

Radius v0.1.1 on the two corpora (TL's run, radius_*_v011_stdout.txt). ais86c: ten phrases in radius, the merged seeds restored
(anchor, sample, pollutant at distance 0 as twin survivors), moored 0.46, mode 0.68, vessel 1.29; two paragraphs cover 8 of 10 -- the two
uncovered are 'sample' and 'pollutant', which live on page 4 (AQS) and are not reached from the AIS seeds within radius 1.697; that is the
tool behaving correctly (two subject domains in one corpus should not be covered by one radius). ipr86a: 'hotelling' reported absent (R6),
which is true of the Iphar text; five phrases, one paragraph, 4 of 5 covered.

What the knowledge base should settle, so the reading has targets rather than titles.
K1 (choice) which Bayesian estimator for a drayage route-choice model with 4-6 alternatives, panel structure by carrier, and route
   attributes measured with error (511GA times, OSM distances): Train ch. 12 and Rossi et al. give hierarchical Bayes mixed logit; the
   question for our frame is whether the carrier-level heterogeneity is identifiable from counts alone (Drakewell, TADA) without a survey.
K2 (exposure) the spatial+ family (have) against Lee-Sarran misalignment control: which handles a monitor network of three sites plus
   PurpleAir better when the confounder (wind sector) is itself spatially smooth.
K3 (planning) Rowangould's near-roadway census method is the denominator our population-weighted delta (hh_pop_weighted_delta_v1.csv)
   needs to be comparable with the national figure; Yuan 2018 is the warehousing-location counterpart of our terminal-adjacency claim.
## READING_NOTES GE -- 2026-10-20 (CEAR v1.0.32, turn 7) -- the PDFs TL placed in literature/: what they fix in our method, with page witnesses

How these were read. Full text of three papers and the MarineCadastre dictionary, searched at phrase grain through the file index with the
seeds of ais86c (hotelling; berth; anchorage; speed threshold; navigational status; stop detection); quotations at paragraph grain follow.
The repo copies need hh_pdf2txt.py before hh_reading_graph/radius run on them locally (cmd block, tags iph86b, chg86a, lee86a, mcd86a).
Nothing below is from memory; each item has its page.

Iphar, Le Berre, Sahuquet, Napoli & Foulquier (2024), Data in Brief 55, 110617.
Q1 p.16 s.4.2.1: raw port calls are "all AIS messages sent with a recorded position within a buffer of ca. 600 m around the surveyed quays and
   wharves", a call opening when SOG falls below 0.5 kn and closing when it crosses 0.5 kn again. Our hotel threshold (1 kn, EPA 2022) sits
   above theirs; Cheng et al. use 0.3 kn. Z3 sensitivity set is therefore {0.3, 0.5, 1.0}, bracketed by the literature, not chosen.
Q2 p.18-20 s.4.2.3 and Fig. 10: four cases in which a call happened but its duration is uncertain (arrival missing, departure missing, both,
   gap inside); a confidence coefficient from time_bef, time_aft and the within-call gap, with six hours as the limit above which a gap is
   "too long". This is the rule for our day-boundary dwell (GA B2): conf < 1 when a hotel interval touches the day edge or has a > 6 h gap.
Q3 p.21 s.4.5: type inference requires >= 90 per cent of known calls at the shared berth from one type AND that type at least half of all
   known calls at the berth. GA Q2 had the 0.9 only; the second condition is added to B1.
Q4 p.21 s.4.4: berths were clustered "manually ... using the QGIS piece of software"; the authors did not trust an algorithmic clustering for
   overlapping polygons. For our single terminal the k-means plan (GA B1) is a first pass and the Garden City polygon from SAGIS is the check.

Cheng, Li, Yan, Cui, Zhang & Liu (2024), Scientific Data 11, 542 (U.S. maritime freight carbon from MarineCadastre AIS 2018-2022).
Q5 p.4 Step 1: stop points are SOG < 0.3 kn; a stay segment is an actual stop when its duration exceeds a threshold; consecutive stays with
   a short gap are merged; p.12: minimum stay 1 h, minimum sailing 1 h. Their stop/move labelling is the same object as our hotel/transit,
   built from the same MarineCadastre files (p.3, Table 2 lists our 17 columns).
Q6 p.6-7 Eqs. 1-2: moving emissions from engine power 9300 kW (general cargo) and 9400 kW (tankers) with SFC 213.1 g/kWh; stop emissions
   from auxiliary power 1776 kW (cargo) and 1985 kW (tankers) times stay time. The auxiliary powers are the scaling E1 uses.
Q7 p.12: their 2018 total (14.41 Mt CO2) against the U.S. inventory (13.9 Mt) differs by 3.67 per cent; p.3: anomalies removed by a median
   filter on speed and distance between consecutive records -- a candidate treatment for our 'unknown' mode (U3) rows.

Lee, Park, Choo & Pham (2020), Sustainability 12, 8231 (Incheon non-GHG inventory, VTS data).
Q8 p.9 Table 5: four phases -- anchorage (propulsion off, auxiliary on, 0 kn), cruise (12 kn), maneuver (about 3.5 kn, both engines),
   hotel (0 kn, auxiliary on). Our v0.2 has no maneuver mode; status 0 with SOG in (0, 1] is counted as hotel today.
Q9 p.10 Table 6 (EPA 2009): auxiliary load factor at hotel 0.10 bulk, 0.19 container, 0.22 general cargo, 0.26 tanker, 0.64 cruise; p.11
   Table 8: auxiliary engine EFs (g/kWh) PM2.5 0.45, SOx 4.24 at 1 per cent sulphur, NOx 13.9. With Q6 these give E1.
Q10 p.13 Table 12: the hotel phase is 41 per cent of in-port PM2.5 and SOx, cruise 51 per cent, maneuver 2 per cent, anchorage 6 per cent.
   For a receptor downwind of berths rather than of the channel, hotelling is the phase that counts; this is the subject-domain reason the
   SO2 vessel line (tab:vesselso2) is predicted on hotelling and not on transit.

MarineCadastre (2026-07-31), AIS Broadcast Points Data Dictionaries, 2 pp.
Q11 p.1: 2018-2024 columns MMSI, BaseDateTime, LAT, LON, SOG, COG, Heading, VesselName, IMO, CallSign, VesselType, Status, Length, Width,
   Draft, Cargo, TransceiverClass (A or B, from 2018). p.2: 2025+ columns are lower-case snake_case (mmsi, base_date_time, latitude,
   longitude, sog, status, transceiver), status domain 1-14 with a lookup table. Rule for hh_ais_bulk_v02 v0.2.2: a column-name map so the
   2025 clip does not repeat the BaseDateTime KeyError; TransceiverClass kept per vessel because class B units (pleasure craft, most of
   'other') report at a lower rate than class A.
Q12 Correction to GB W2: the dictionary states no one-record-per-minute rule. That claim came from memory of the MarineCadastre FAQ and is
   UNVERIFIED; what is verified is the measured rate (hotel 18.8, transit ~47 msgs per vessel-hour), consistent with a per-minute cap but
   also with receiver coverage. The U1 direction (counts are not time) stands on the measured rates.

The EPA 2022 guidance PDF and the Ocean Engineering method paper remain the two retrievals that would close Q8 (maneuver band) and Q2.
## READING_NOTES GG -- 2026-10-20 (CEAR v1.0.32, turn 9) -- Kait's three resources, and what each can and cannot supply

Public Environmental Data Partners mirror of EJScreen (pedp-ejscreen.azurewebsites.net). The page states it is an unofficial copy hosted after
the federal site; it serves the EJScreen indicators (environmental burden and demographic percentiles) with the usual map tool [fetched 2026-10-20].
Use: block-group percentiles for diesel PM, traffic proximity and PM2.5 for Chatham County as the --indicator input of hh_holc_routes.py; the
caveat is that the mirror's vintage (2024 release) must be printed with the result.
EPA 19 January 2021 snapshot, Download EJSCREEN Data: "Expert/advanced users can download raw data files that include the full EJSCREEN
dataset as a geodatabase or comma separated values (CSV)"; documentation and files at ftp://newftp.epa.gov/EJSCREEN/ [fetched 2026-10-20]. The
FTP host is the 2021 snapshot's pointer and may not resolve; the mirror is the live source, the snapshot is the provenance record.
Mapping Inequality (dsl.richmond.edu/panorama/redlining). The data page did not fetch from here (site blocked the agent); the Savannah 1937
HOLC polygons with grades A-D are downloadable from the site's data section as GeoJSON or shapefile; TL downloads it into met\ and records
the path in the inventory before hh_holc_routes.py reads it (index before mirroring).

Reading that frames the test (already in literature/): Mohai & Saha 2015, 'Which came first, people or pollution' -- the HOLC grade is fixed
in 1937, the terminal and the connector roads came after, so grade -> route proximity is a disparate-siting test; Lane et al. 2022 (have)
is the national result that D-graded tracts show higher present-day NO2 and PM2.5; Rowangould 2013 (wish list) gives the 300 m near-road band.

The graph and radius could not run on the new PDFs this turn either: hh_pdf2txt crashed on a cp1252 console (U+2011 in a filename) before
reaching literature\; patch_pdf2txt_utf8 fixes the console encoding and the cmd block reruns it on the four files only.
## READING_NOTES GG -- 2026-10-20 (CEAR v1.0.32, turn 9) -- Kait's three resources, and what each can and cannot supply

Public Environmental Data Partners mirror of EJScreen (pedp-ejscreen.azurewebsites.net). The page states it is an unofficial copy hosted after
the federal site; it serves the EJScreen indicators (environmental burden and demographic percentiles) with the usual map tool [fetched 2026-10-20].
Use: block-group percentiles for diesel PM, traffic proximity and PM2.5 for Chatham County as the --indicator input of hh_holc_routes.py; the
caveat is that the mirror's vintage (2024 release) must be printed with the result.
EPA 19 January 2021 snapshot, Download EJSCREEN Data: "Expert/advanced users can download raw data files that include the full EJSCREEN
dataset as a geodatabase or comma separated values (CSV)"; documentation and files at ftp://newftp.epa.gov/EJSCREEN/ [fetched 2026-10-20]. The
FTP host is the 2021 snapshot's pointer and may not resolve; the mirror is the live source, the snapshot is the provenance record.
Mapping Inequality (dsl.richmond.edu/panorama/redlining). The data page did not fetch from here (site blocked the agent); the Savannah 1937
HOLC polygons with grades A-D are downloadable from the site's data section as GeoJSON or shapefile; TL downloads it into met\ and records
the path in the inventory before hh_holc_routes.py reads it (index before mirroring).

Reading that frames the test (already in literature/): Mohai & Saha 2015, 'Which came first, people or pollution' -- the HOLC grade is fixed
in 1937, the terminal and the connector roads came after, so grade -> route proximity is a disparate-siting test; Lane et al. 2022 (have)
is the national result that D-graded tracts show higher present-day NO2 and PM2.5; Rowangould 2013 (wish list) gives the 300 m near-road band.

The graph and radius could not run on the new PDFs this turn either: hh_pdf2txt crashed on a cp1252 console (U+2011 in a filename) before
reaching literature\; patch_pdf2txt_utf8 fixes the console encoding and the cmd block reruns it on the four files only.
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
## READING_NOTES GI -- 2026-10-20 (CEAR v1.0.32, turn 12) -- Spadon et al. (AISdb, Dalhousie, preprint 2024) and the verify run as a reading of the wish list

Spadon, Kumar, Chen, Smith, Hilliard, Vela, Gehrmann, DiBacco, Matwin & Pelot (2024). Maritime tracking data analysis and integration with
AISdb (preprint, Elsevier submission; arXiv 2407.08082). In literature/ as 2024-Maritime-Tracking-Data-Analysis-and-Integration-with-AISdb.
Q1 p.3 s.3.2.3: trajectory segmentation by thresholds on speed v and distance m between consecutive messages of one MMSI, "if v <= V and
   m <= M ... a segment is considered"; p.3 s.3.2.4: a noise score S = m / (m + t) when the thresholds hold and -1 otherwise, the trajectory
   rebuilt by concatenating the highest-scoring segments. Fig. 3 p.5 gives their defaults: split at 24 h gaps, distance threshold 200 km,
   speed threshold 50 kn, then 5-minute time interpolation. These are the three rules a per-vessel pass of our clip would need (GF R1):
   gap split, implausible-jump removal, uniform resampling -- the last is what makes vessel-hours exact rather than "one report suffices".
Q2 p.3 s.3.2.2: three table kinds on import -- static (ship characteristics), dynamic (movements), aggregated per MMSI -- the same split
   our per-(hour, MMSI, cls) reduction makes implicitly; the static table is where VesselType and TransceiverClass belong once, not per row.
Q3 p.4 s.3.2.9: "AIS data for many vessels often lacks static information"; AISdb fills it from MarineTraffic. Our 'other' class (GB W4) is
   partly this gap; Iphar's berth inference (GE Q3) is the free alternative to a commercial register.
Relevance. AISdb is open source (SQLite or PostgreSQL, Rust callbacks) and reads NM4 and CSV; the one-year 2023 frame clip we stream could
be loaded into it for the per-vessel pass instead of a second bespoke clip. Candidate for DATA_GRAB_CANDIDATES as tooling, not data.

The verify run as text (ref_verify_2026-10-20_v3_stdout.txt). 15 MATCH, 8 NOT_FOUND. Of the eight: five are books or reports (Train,
Rossi, Hensher, Banerjee, Cressie, EPA 2009, EPA 2022) for which Crossref offers chapter or review DOIs at sim 0.2-0.56 -- books are
cited without DOI and stay; one is the Iphar OE 2024 line where Crossref's top hit (sim 0.17) is unrelated and the DOI copied from the
paper's own reference list stands under W1. Two MATCHes need a hand check: Chambliss 2021 matched a ChemRxiv preprint DOI
(10.26434/chemrxiv-2021-p0mc7-v2) and Lane 2022 matched the supplementary file (10.1021/acs.estlett.1c01012.s001); the journal DOIs are
the parent records. Rule W4 for the verifier: strip a trailing .sNNN, and prefer type journal-article over posted-content when both
exceed the threshold.
## READING_NOTES GK -- 2026-10-20 (CEAR v1.0.32, turn 14) -- Kapsar, Sullender, Liu & Poe (2022), Data in Brief 44, 108531, read in full text

On the Consensus footer. The 'Upgrade to Consensus Pro' line in turn 13 was a mandatory footer the connector attaches and requires me to
reproduce; it is not my recommendation and nothing in our method depends on the paid tier.

Kapsar et al. 2022 (North Pacific and Arctic marine traffic dataset), in literature/.
Q1 p.5 s.2.1: 1,169,510,073 messages in 1,462 daily CSVs; position and static messages separated ("position messages ... are not prone to
   human input error whereas static messages are manually input"); missing coordinates or MMSI shorter than eight digits removed; a speed
   filter at 100 km/h (about 54 kn) on Euclidean speed between successive points removes GPS jumps. Our v0.2 has no between-point filter; Z4.
Q2 p.6, p.8: ship type from the two-digit code (7X cargo, 8X tanker, 30 fishing), static joined to position by MMSI; NA ship types were
   "predominately associated with non-ship entities (aids to navigation, terrestrial AIS receivers, floating platforms) and were removed".
   Our 'other' class holds a non-ship component; B1 adds: an MMSI that never moves all year is a fixed station, not a moored vessel.
Q3 p.7-8, Table 2: unique MMSIs, operating days (MMSI x date), mean and sd of SOG per hex; "a small number of unique ships and a large
   number of operating days would indicate potential lingering activity"; long-fast = > 65 ft and > 10 kn. The sd of SOG separates transit
   cells from lingering cells without a threshold -- a check on our 1 kn rule (Z3).
Q4 p.8-9: daily tracks by linear interpolation; spoofing removed by a 10,000 km daily limit; 30 +- 8 per cent of MMSIs but only 14 per
   cent of messages removed -- many MMSIs with few messages each, as our 'other' will show.
Q5 p.10: satellite passes rose from ~70 to ~700 per day over 2015-2020 while the number of ships detected did not rise: message counts
   measure the receiver, vessel counts measure the fleet -- U1 and G1 from another dataset.
## READING_NOTES GL -- 2026-10-20 (CEAR v1.0.32, turn 15) -- the year as text: 312 daily totals read against the literature in hand

W5 Two peaks, not one. Transit peaks in April-May (539, 498) and October-November (484, 528), troughs in January-February (365, 381), July
   (372) and December (360); hotelling follows (2306-2347 spring, 2426-2577 autumn). The second harmonic carries seven times the amplitude of
   the first for transit (0.198 vs 0.026), twice for hotelling, Pr 1.000. Xiao 2023 (GF Q2) and Lee 2020 (GE Q10) cover no full year at daily
   grain; Feng et al. 2018 (cited by Xiao p.2) report a March-April peak on the Yangtze. The Savannah pattern is the container trade's
   spring restocking and autumn pre-holiday peak; the GPA throughput series in met/ is the check.
W6 Holidays. Transit falls 51 per cent on six calendar holidays (Pr 1.000): 12-25 at 82 and 12-26 at 105 against a December mean of 360;
   hotelling does not move (+4 per cent). Ships stay at berth over Christmas -- a two-day natural experiment of hotelling without transit.
W7 Weekend. Transit -7 per cent (SUPPORTED_NEG), hotelling flat (UNRESOLVED) on 312 days -- GC confirmed.
W8 Residual adjacent-week rho 0.42-0.52 after two harmonics: the EN two-week block applies to daily vessel-hour models.
## READING_NOTES GM -- 2026-10-20 (CEAR v1.0.32, turn 16) -- the full-year table read against GI and GJ (no new text: the addendum-b PDFs are still binaries)

The full-year elasticity 0.35 [0.21, 0.49] is where Donateo 2014 (GJ Q2: ships 7.4 per cent, with harbour 9.3 per cent of PM2.5) and
Tseng 2024 (GJ Q4: auxiliary engines 3.8-8.3 per cent) would put the whole dilution-governed local share of a port-city receptor if ships
are one component among several: a third local, of which ships are plausibly a third again -- a ship contribution of order 0.1 of daily
PM2.5, about 1 ug/m3, which is what Kotrikla 2025 (GJ Q1) found pooled (1.7 ug/m3, 19 per cent) beside the quay and what a daily model
cannot see at 3-5 km. The lag-1 placebo (Pr background 0.96) is Toscano 2022's point (GJ Q3) in our frame: the regional two thirds respond
to no local wind, today's or yesterday's. Reading queue for GN once text exists: kot86a, don86a, dem86a; GPA throughput against W5.
## READING_NOTES GN -- 2026-10-21 (CEAR v1.0.33, turn 17 close-out, re-issued in turn 18) -- corrections to GI-GM, no new text

GN was delivered in turn 17 as a generated file only; this is its repository copy. Content: the GI-GM phrases 'local share 0.35 [0.21, 0.49]',
its floors and ceilings, and 'the lag-1 placebo proves a same-day physical effect' are withdrawn as inferences. The identity
C = B + Q (u sigma)^-1  =>  -d log C / d log u = L / C  holds pointwise with B, Q, sigma fixed; a regression across days fixes none of them, and
wind speed co-varies with mixing height, stability and synoptic origin. b_logws = -0.345 [-0.499, -0.206] (lag 0) and -0.079 [-0.233, 0.055]
(lag 1) stand as exploratory associations graded under tab:programme. An UNRESOLVED weekend term is not flatness and not an instrument.
## READING_NOTES GO -- 2026-10-21 (CEAR v1.0.33, turn 18) -- Karner, Eisinger & Niemeier (2010), ES&T 44(14):5334-5344, read through hh_reading_graph (kar86a) and hh_reading_radius

Status of the text: an EXCERPT (text_lit/repo/karner2010_nearroad_excerpt.txt, 9 journal pages: abstract, methods, results, Tables 1, 2, 5,
limitations, future research) transcribed natively from the Dropbox PDF text extraction; the full pdf2txt run is in the cmd block and the graph
is to be re-run on it (same tag, --maxdf 0.25). Graph (native, this turn): 77 nodes, 420 PMI edges; seeds edge-of-road, background normalization,
distance to background, wind direction, PM2.5; lift of PM2.5 10.1 (the seed sits in its own neighbourhood: 'disagreement between tests', 'does not
vary by distance'); top edges distance-to-background--reach-background (3.33), kruskal-wallis--anova (3.21), nighttime--near-road pollutant (3.21).
Radius 1.298 (median edge x 2) returned 7 paragraphs covering 10 of 11 radius phrases (graph/karner2010_nearroad_excerpt__kar86a_radius_v1.md).
Q1 p.5334: 41 studies, 780 distance-concentration pairs, 263 measurement sets; edge normalization: nearly all pollutants reach background by
   115-570 m; background normalization 160-570 m; three decay classes: rapid (>= 50 per cent by 150 m: CO, UF1), gradual (benzene, NO2),
   none (PM mass). Foundation sentence for the traffic -> residence link: a receptor 3-5 km from the terminal gates is outside every daytime
   gradient in the synthesis, so a truck signal at 1002 or in the four communities is a corridor signal (Louisville Rd, GA 21, I-516), not a
   gate-proximity signal; the community perimeters from Kait decide which blocks sit inside the 150 m, 300 m and 570 m bands.
Q2 p.5335: only wind-from-road observations were pooled; parallel-wind sets excluded -- the same design decision as our port-sector predicate
   at 1002; the GI-GM wind-speed models should be conditioned on sector before the log-wind slope is interpreted.
Q3 p.5335-5336: normalising to traffic volume or meteorology fails across studies for want of common temporal resolution; loess alpha 0.70-0.75
   set by eye; ANOVA checked by Kruskal-Wallis because near-road concentrations are right-skewed with many low values -- the distribution
   diagnostic we never ran on SO2 and the traffic counts (now F10c in hh_scale_var_decomp).
Q4 p.5339-5340: PM2.5 does not vary with distance in the background-normalised ANOVA, yet Kruskal-Wallis rejects and the edge-normalised curve
   declines 22 per cent to 986 m without levelling: PM2.5 is the weakest, longest gradient, which is why a daily PM2.5 model at 3-5 km cannot
   resolve a ship or truck term (GM) and why NO2 (TEMPO, TROPOMI; 42 per cent decline, levelling at 550 m) is the better community-scale tracer.
Q5 p.5342: nighttime or presunrise conditions lengthen the decay distance to two or three thousand metres (Hu et al. 2009, in literature/);
   ultrafine number at night can exceed daytime despite less traffic. This is the physical premise behind fig_night_grid and the stability
   slices: the residential exposure window is the stable night, not the daytime traffic peak -- caption fig_night_grid against this sentence.
Q6 p.5342: concentrations averaged over longer periods vary less than short-interval ones; a background not averaged over the same period as the
   near-road value biases the gradient -- the averaging-period mismatch fig 10 commits when it sets annual bars beside daily claims.
Reading queue: Hu et al. 2009 (pre-sunrise wide-area impact, 1.18 MB, extractable), Zhou & Levy 2007 (spatial extent meta-analysis, to acquire),
Baldauf et al. 2008 (noise barriers; the GA 21 sound walls), Zhu et al. 2002 (already in literature/).
## READING_NOTES GP -- 2026-10-21 (CEAR v1.0.33, turn 19) -- the turn-18 run read back: fig:westside is the F10 figure; existing lit86a graphs on Hu et al. 2009 and Karner 2010 (existing outputs, not fresh runs)

D10 failure recorded first: the inventory already held text_lit\repo\literature\2010 Near-roadway air quality ... .txt (65 KB, full text), a lit86a graph
run and a trap86b run on Karner, and terms/bigrams files; the turn-18 excerpt (kar86a) duplicated work the index would have shown. The pdf2txt command in
the turn-18 cmd block was also wrong: hh_pdf2txt.py is a batch indexer with no positional arguments; it re-indexed everything and 'kept' the Karner text.
The excerpt stays as a page-marked reading aid; kar86b (full text) is the run of record, in the cmd block below with --maxdf 1.0.
Fig listing (fig10_candidates_stdout.txt): 22 figure environments; the only annual/yearly caption is fig:westside at line 1958 ("Annual mean PM2.5 at
the west-side regulatory monitors, 1999--2026 (AQS 0017, 0091, 1002 FRM, 1002 T640), one mark per series-year"); ordinal 10 is fig:so2cp (monthly p99 of
hourly SO2), which aggregates hour -> month, not -> year. The contradiction therefore lives in fig:westside; fig:so2cp needs the monthly-aggregation
version of the same rule (F10 at month grain: between-month share printed; the p99 of an hourly series is a within-month statistic, admissible as such).
Hu et al. 2009 lit86a graph, read from the existing nodes file: seeds were wind, distance, upwind, downwind -- the book's global hubs -- so lift collapsed
(wind 4.3 is the only seed above 3) and every node has grep_ok = False under --maxdf 0.25 on a 9-page paper (df_pages 0.44-1.0 for all hubs). That run
was uninformative by construction and is to be redone with --maxdf 1.0 and seeds pre-sunrise; wide area; background levels; ultrafine; winter season,
which the nodes table shows as the paper's own neighbourhood (pre-sunrise 80 sentences, 8 pages; wide area 10 sentences; winter season 15 sentences).
AIS 2023 transit under F10 (scale_decomp_ais_transit_stdout.txt): n 312, skew 0.08 on the identity scale, log skew -1.64 -> identity scale chosen;
variance shares month-in-year 0.468, week-in-month 0.173, day-in-week 0.360; year share 0.000 because one year only (trivially; F10b needs >= 2 years).
The month share near one half is the S2 two-peak structure of GL in another form: for daily vessel-hours the season carries half the variance, so any
vessel term in a PM model that omits the second harmonic is confounded by construction -- the GL rule confirmed from the decomposition side.
## READING_NOTES GQ -- 2026-10-21 (CEAR v1.0.33, turn 20) -- the turn-19 run read back: PM2.5 at 1002 under F10, SO2's real location, what the inventory already held on SO2 distribution

PM2.5 1002, 24-HR BLK AVG, POC min, westside file (scale_decomp_pm25_1002_west_stdout.txt): n 2989 over 2017-2026, so the 1002 FRM-equivalent daily record
begins in November 2017 (52 days), not 1999 -- the 1999 start of fig:westside belongs to 0017 and 0091. Skew 2.20 identity, 0.25 log -> log scale.
Shares: year 0.035, month-in-year 0.122, week-in-month 0.264, day-in-week 0.579: the annual bars carry 3.5 per cent of the variance; week and day
carry 84 per cent. Year effects relative to 2017 (a 52-day base, which v0.2 now forbids): 2018 -0.17 [-0.31, -0.07] SUPPORTED_NEG, 2020 -0.13
SUPPORTED_NEG, 2024 -0.25 [-0.38, -0.15] SUPPORTED_NEG, 2025 -0.19 SUPPORTED_NEG; 2019, 2021-2023, 2026 UNRESOLVED. Raw annual means 10.75 (2017,
52 days), 8.46, 8.97, 8.91, 10.16, 9.69, 9.51, 8.08, 8.53, 8.91. Read: against a November-December base every year looks lower because the base is a
winter fragment -- the seasonal harmonics cannot absorb a base year that has no summer. With base 2020 (first >= 300-day year) the contrasts are to be
re-read; the caption already in the TeX (turn 19) carries the 2017 base and is replaced by --replace in the cmd block.
Partial years: 2017 (52), 2022 (279), 2026 (243 to June 30) are flagged; 2018 (315), 2019 (318) pass the 300-day rule but sit near it.
SO2 daily does not exist in met\aqs_daily (the westside file is 88101 only: 0 rows for 42401). SO2 hourly exists at met\aqs_region\hourly_42401.csv.gz
(full AQS header: site_number, date_local, time_local, sample_measurement, detection_limit, qualifier) and met\aqs_hourly\h_42401_2024..2026.csv
(site, poc, param, duration, datetime_gmt, value, qualifier). The inventory also holds met\screen_parity_so2_v1.csv with share_nonpos, skew, skew_log,
boxcox_lambda, eta2_month, rho1, n_eff per site and metric, and hh_aggaudit_so2_M1..M5 (skew, excess kurtosis, Shapiro p raw and log, cool-warm
contrast, site interaction, quarter balance, p99 over p50 with share >= MDL) -- the SO2 distribution and space-time diagnostics were run before
(turn-era FX-GB) and the claim 'we did not diagnose SO2' in the turn-18 brief is therefore too strong: what was not done is the F10 scale
decomposition with the hour-in-day share, which v0.2 --hourly supplies, and the join of those audits to fig:so2cp's caption.
AIS hotel (scale_decomp_ais_hotel_stdout.txt) was staged; its shares are read next turn beside transit.
## READING_NOTES GR -- 2026-10-21 (CEAR v1.0.33, turn 21) -- the turn-20 run read back: nothing ran; the p.33 box read as text

What the paste shows. `git stash pop` left hh_scale_var_decomp.py in conflict ("U", both modified: the v0.1.1 patched copy in the stash against the v0.2
file pushed from the sandbox). Every later python call on that file hit the conflict markers, so the four scale runs, the selftest and the caption
--replace produced no output (findstr printed nothing; met\year_effect_pm25_1002_west.csv still has no base column); hh_pushdoc then reported
'Everything up-to-date' because an unmerged path blocks the commit. Nothing from turn 20 reached the repo from your side except the inventory listing.
The box at p.33 (lines 1305-1316, 'Aggregation admissibility under the screens of \S5'), read from tex_lines_1297_1322.txt: Stage, Note, Oath 1-3,
Note (cross-site pooling), Pigeonholes, Staircase, Status -- the Staircase line is one 900-character sentence carrying twelve intervals; it is the line
that runs past the margin (line 8 of the box) and the 3.0 pt overfull upper part at input line 1316 is this box's closing. Two literal \S5 (box title,
tab:metricaudit caption) violate the secref stylometry. The box already states the day-only rule (Oath 1-2, Status) that fig:westside contradicts; the
F10 numbers belong in it as a fourth Staircase line, which the patch adds (shares are base-independent, so the turn-19 numbers stand).
Still unread this turn: the hu86b and kar86b radius markdowns (pushed by you in turn 19) -- queued for GS with the full-text graph read.
## READING_NOTES GS -- 2026-10-21 (CEAR v1.0.33, turn 22) -- Hu, Fruin, Kozawa, Mara, Paulson & Winer (2009) Atmos. Environ. 43(16):2541-2549, read natively through hh_reading_graph (hu86c) and hh_reading_radius; the turn-21 F10 numbers read back

Tool finding first. Your hu86b radius returned one paragraph covering 5 of 5 phrases: the repo text carries no blank lines inside a page, so R4
makes each page one paragraph and page 1 (title, abstract, introduction) satisfied the whole radius. The excerpt pushed here splits pp. 2-6 into
paragraphs; hu86c: 51 nodes, 192 PMI edges, seeds temperature inversion (lift 19.2), decay constant (19.2), wind speed (6.2), traffic counts,
upwind (3.8); top edges vertical mixing--temperature profiles (2.66), counts--counts freeway (2.15), nocturnal radiation inversion--area (1.97);
radius 3.196 returned 5 paragraphs covering 9 of 10 phrases. Patch for the pipeline: hh_pdf2txt (or a post-pass) must insert a blank line at
every sentence-final full stop followed by a capitalised line start, else radius reads pages (queued, Z6).
Q1 p.2: night studies before 2009 found 50 000 per cm3 UFP 500 m downwind at 25 per cent of peak traffic (Zhu 2006) and 30-80 per cent of
   centreline at 800 m (Fruin and Isakov 2006): traffic volume and concentration decouple at night -- the counts-to-concentration link is
   conditional on stability, which is the premise P3 of GO stated by its own literature.
Q2 p.3: wind 0-1.0 m per s on all five pre-sunrise runs, airport within 0.3 m per s of the platform; wind direction variable enough that the
   nominal upwind side received plume 600 m out -- a sector predicate on hourly wind at these speeds is unreliable, which bears on our 1002
   port-sector predicate at calm hours: calm hours (u < 1 m per s) need their own stratum, not a sector.
Q3 p.3-4: surface inversion to 190-300 m (profiler at LAX, 8 km away); stable to 190-260 m with capping inversion in summer; the shallow mixed
   layer thinner in March than in June/July. Our KSAV-derived stability classes stand in for this profiler; the night-grid slices should be
   captioned with the inversion depth they imply, not with a Pasquill letter alone.
Q4 p.5-6: C = a + exp(-b x) with b = 0.0098 per m by day (Zhu 2002b) and 0.0018 per m pre-sunrise -- e-folding 102 m against 556 m; UFP at
   40 per cent of peak 1200 m out, above background to 2000 m, background only at 2600 m. For the four communities this gives the night-time
   reach of Louisville Rd, GA 21 and I-516 as 2-3 km, which covers every residential block in the perimeters Kait is sending; by day the same
   corridors reach 115-570 m (Karner GO Q1). This is the pair of decay constants the SIGNPOST panel needs: b_day = 0.0098, b_night = 0.0018.
Q5 p.6: winter-to-summer traffic ratio 2.1 (715 vs 340 vehicles per 5 min) against UFP ratio 2.2-3.0; UFP and NO at 950 m correlated with
   freeway counts. Under stability the concentration scales with the count -- which is why the TADA heavy counts become informative for the
   residential nights and not for the daytime means, and why the night-grid figure (fig:nightgrid) and the counts audit (tab:metricaudit) belong
   in one argument.
The F10 numbers from the turn-21 run (scale_decomp_*_stdout.txt). PM2.5 1002, base 2018 (first year with >= 300 days): 2021 +0.17 [0.06, 0.30]
SUPPORTED_POS; 2019, 2020, 2023, 2024, 2025 UNRESOLVED -- the 2017-based SUPPORTED_NEG verdicts of turn 19 vanish with the base, as GQ predicted.
SO2 1002 (hourly -> daily, 3419 days, log scale, 2.1 per cent non-positive): hour-in-day share 0.667; daily shares year 0.164, month 0.259,
week 0.129, day 0.448; year effects against 2017: 2019 +0.71, 2021 +0.53, 2023 +0.52, 2024 +1.04 [0.76, 1.37] SUPPORTED_POS; 2025 -0.31
[-0.69, 0.14] UNRESOLVED. SO2 0021 (3430 days, identity scale because 12.0 per cent of daily means are non-positive): hour-in-day 0.641; year
0.098, month 0.240, week 0.123, day 0.538. Reading: SO2 at 1002 carries five times the between-year share of PM2.5 (0.164 vs 0.035), and the
2024 year is 2.8 times 2017 on the daily mean -- the regime that fig:so2cp shows as a monthly p99 is a year-and-month structure, not an hourly
one; the 2025 drop after the IP shutdown window is in the expected direction but UNRESOLVED on nine months of 2025 against a two-week block
bootstrap. The 0021 negative daily means (12 per cent) are instrument offset, not atmosphere: the identity scale is forced, and a censored
treatment (GQ, queued) is the proper fix before any 0021 year effect is quoted.
## READING_NOTES GT -- 2026-10-21 (CEAR v1.0.33, turn 23) -- Hricko (2008) EHP 116(2):A78-A81 through hh_reading_graph (hri86a) and hh_reading_radius; the meteorology and redlining questions answered from the record

hri86a (native): pp. 3-4 paragraph-split; seeds access road, truck trips, land use (lift 21.9 each, single-sentence phrases), 500 feet (9.2); hubs
school (3.0), railyard and 'schools and homes' (2.1); top edge railyard--schools and homes (2.40), then neighborhood--through--terminal (1.59, the
Rosemont sentence); radius 2.620, 3 paragraphs cover 8 of 9 phrases.
Q1 p.A79: EPA (Federal Register, 22 Aug 2007) -- communities adjacent to ports and heavily trafficked goods-movement corridors are the most
   significantly impacted. The corridor, not the gate, is the EPA's own unit, which is the frame GO Q1 reached from Karner.
Q2 p.A79-A80: CARB 2005 -- no new schools or homes within a mile of a railyard or 500 feet (152 m) of a busy highway; SB 352 the same 500 feet for
   schools; a truck expressway nonetheless proposed within 100 feet of homes; the EIS calls the proximity evidence 'premature'. 500 feet is the
   regulatory daytime band and sits inside Karner's 115-570 m; our 300 m route buffer in hh_holc_routes is between the two and is now justified by both.
Q3 p.A80: Rosemont, Charleston -- 'an access road and off-ramp will go right through our Rosemont community as trucks leave the port terminal for the
   nearby interstate highway'; terminal expansion tripling container volume, thousands more truck trips a day through a low-income Black
   neighbourhood. This is Kait's claim in another port city, documented in 2008, and the shape of the siting-on test: terminal -> connector -> interstate
   through the graded neighbourhood.
Q4 p.A81: Savannah is named in 2008 as a harbour-deepening project for ships carrying twice the containers -- the growth premise behind W5's two
   peaks and the TEU series.
Meteorology, status from the record (GF, GG, GI, GN, GS). The wind and rain coefficients came out SUPPORTED_NEG on log PM (ventilation and washout),
which is the physics the screening assumed; the 'weakly' is the daily-mean dilution of GF (a 3-5 km receptor, 24-hour mean, perhaps 6-8 downwind
hours), not weak physics. What changed: LF (likelihood-free first, forms read from the data), Model C with log wind (b = -0.345 [-0.499, -0.206]
lag 0; -0.079 lag 1), the source-share reading of that slope withdrawn (GN, D14); the hourly, downwind-conditioned, terminal-only design (GF R1-R5)
is the real test and has not run; S3 (calm-hour stratum) and the night-stability interaction come from Hu (GS). Literature in hand: Schulte and
Venkatram 2018, the 2006 finite-line-source and 2013 near-surface plume papers, AERMOD and RLINE guides, Hu 2009, Karner 2010; the storm mask uses
met\hh_so2_storm_test_v1.csv and the StormEvents files in open_data\storm. Data still wanted: the 2023 hourly PM and SO2 at 1002 (AQS sample pulls),
KSAV sigma-theta already in met. So: direction resolved, magnitude explained, the identifying hourly design not yet run.
Redlining, status from the record (EC-EK, ER-EX, GG). Done: the Lane 2022 block file (HOLC.all 2022) extracted for Savannah, 60 of 60 workbook cells
reproduced; five-stratum Identity K: Black-White NO2 gap 1.556 ppb = 0.434 between + 1.122 within (72 per cent within), PM2.5 0.858 = 0.233 + 0.625;
ungraded blocks supply the largest within term; grade D reversed inside the A-D core (-0.54); E2 reweighting and E3 exposure-error stable CUA-wide;
in the TeX as tab:lanescope, dr:redline, fig:lanesplit. The TEMPO HOLC contrast was TOO-THIN (one cell per grade). Not done: hh_holc_routes.py (the
siting-on test on routes and EJScreen percentiles) has only its selftest; it waits on the 1937 GeoJSON (26 polygons pulled: A 3, B 8, C 4, D 8, E 3),
the designated-route subset, the four perimeters, and the EJScreen block-group table from Kait's mirror (pedp-ejscreen.azurewebsites.net; the EPA
2021 snapshot download page; Richmond's Mapping Inequality). Kait's historical claim (grades before the port; roads cut through) is Oath 1 of the
new box; Hudson Hill's 1939 annexation and port-built housing (Mutual Fertilizer, Union Bag, shipyard housing) are in the FQ-FS palette notes and
belong in the box's Note once a dated source for each is in literature.
## READING_NOTES GU -- 2026-10-21 (CEAR v1.0.33, turn 24) -- Giuliano & O'Brien (2007) Transp. Res. D 12:460-473 through hh_reading_graph (giu86a) and hh_reading_radius; the turn-23 run read back

giu86a (native): pp. 1-8 paragraph-split; seeds paid by the load (lift 9.7), turn time (3.4), gate hours (3.2), queuing (2.5), appointment system (1.8);
top edges idling--penalty (2.48), appointment system--required (2.20), off-peak--gate (1.79), transaction--turn time (1.79); radius 2.118, 2 paragraphs
cover 8 of 9 phrases (pp. 7 and 8: the trucker-incentive paragraph and the turn-time paragraph).
Q1 p.460: AB 2650 (enforced July 2003) let terminals choose gate appointments or 70 weekly gate hours to cut queues; 'no evidence of reduced queuing
   or transaction times, and hence that AB 2650 did not result in reduced truck emissions'. The one state regulation on terminal operating practice
   aimed at emissions produced no measurable queue change -- the municipal-lever literature's negative result, and the baseline for any gate-side
   proposal at Garden City.
Q2 p.462: port routes carry 12-14 per cent heavy-duty share against 2-3 per cent on other highways; vessels 59 per cent of port diesel PM, trucks 10
   per cent; trucks regulated because they are visible and local. The 12-14 per cent heavy share is the magnitude our TADA corridors (051-0700,
   051-1113, heavy share rising 1.4 and 2.4 points per year) can be compared against.
Q3 p.465-467: an incentive to discourage appointments (more appointments, more fine exposure); terminal operators not required to report use;
   appointment share from almost none to 30 per cent; one inspector for the whole complex, 12 inspections a day, no fines ever imposed; queues 5-26
   min average, 5-122 min maximum. A rule with no measurement and no enforcement is indistinguishable from no rule -- the design lesson for the
   CEAR asks (gate-hour or appointment proposals need a measured queue series first).
Q4 p.466-467: truckers paid by the load, not by the hour; 63 per cent of appointments kept (6-100), missed mostly for terminal delay; firms using
   appointments for more than 35 per cent of transactions reported longer turn times (3.0 h against 2.4 h). The pay structure is the mechanism that
   makes residential-road routing rational for a drayage driver (minutes saved are paid, residents' exposure is not) -- the premise the route-choice
   model (L3, Train 2009 priors) needs as its utility specification.
Turn-23 run read back. The siting-on box compiled; hygiene clean (0 residual hits); one undefined hyperref (dr:redline, line 1327) because the
redlining derivation's label is not 'dr:redline' -- fixed by patch_siting_fixref_v1, which reads the real label from the TeX. The inventory holds all
four siting inputs except EJScreen: open_data\holc\savannah_holc_v1.geojson (26 polygons), open_data\census\chatham_bg_2023_v1.geojson (block
groups, 1.4 MB), met\osm_routes_geom_v1.jsonl (ORS gate->I-516 routes) and open_data\osm\roads_bbox_v1.geojson (3.8 MB, hgv tags),
open_data\sagis\savannah_neighborhoods.geojson (Hudson Hill, Woodville, West Savannah, Ogeecheeton). met\osm_corridor_tags_v1.csv has no geometry
and is not the routes file. hh_holc_routes v0.2 reads these directly; the cmd block runs it twice (ORS routes; designated OSM roads) so the
route definition is a sensitivity, not a choice.
## READING_NOTES GV -- 2026-10-22 (CEAR v1.0.33, turn 25) -- the first Savannah siting run read; Houston, Krudysz & Winer (2008) TRR 2067:38-46 through hh_reading_graph (hou86a) and hh_reading_radius

The siting run (holc_routes_ors/osm_stdout.txt; native re-analysis in holc_routes_osm_reanalysis_stdout.txt). Block groups are the wrong grain for the
grade question: 41 of 246 Chatham block groups lie inside the 1937 survey, and the grades split A 4, B 19, C 8, D 4, E 6 -- under rule T1 (fewer than
8 units on a side) every grade contrast is TOO-THIN, and the SUPPORTED_NEG the v0.2 run printed for D minus A+B rested on four D units all at route
share exactly 0, a degenerate posterior, now refused by T1. The one contrast with enough units, inside the 1937 survey against outside, is
0.022 [-0.024, 0.094], Pr 0.81, UNRESOLVED; route-adjacent block groups are 22 per cent inside and 18 per cent outside. Descriptively, the four D
block groups carry no designated-route area, the six E polygons (Mapping Inequality's industrial code) the most (0.23), and A 0.07, C 0.10, B 0.03.
The four communities: 'Hudson Hill' and 'Ogeecheeton' were not found because SAGIS names them 'Hudson Hill/Bayview' and 'Ogeecheeton/Dawes Avenue'
(met/neighborhoods_sagis_v1.csv); West Savannah (4 block groups) and Woodville (1) were found, and three of those five were graded B in 1937, two lie
outside the survey. Two readings follow, neither a verdict: (a) the 1937 map's D grades are not where the designated truck roads run today, which
is consistent with Kait's chronology (the terminal and connectors came after and outside the 1937 city; Hudson Hill annexed 1939) and inconsistent
with the simple form 'the roads were put through the D-graded blocks'; (b) the pollutant-by-grade gap Lane's block file shows (D 2.4 ppb above
the CUA mean) therefore cannot be explained by designated-route proximity at block-group grain, which leaves the finer road network (the
'surface streets' of Houston below) and the industrial E zoning as the candidates. Both go to the T2 run (26 HOLC polygons as units) and to a
road definition that includes the OSM roads tagged hgv=designated below trunk class.
hou86a (native): pp. 1-5 paragraph-split; seeds sensitive land uses, feeder routes, video measurements (lift 15.9), passenger (2.2), surface streets
(2.1), truck traffic (1.8); top edges intermodal--container trucks (2.16), commute--passenger (2.16), transloading--transfer (2.16); radius 2.886,
2 paragraphs cover 6 of 7 phrases.
Q1 p.38: 400-600 heavy-duty diesel trucks per hour for several hours immediately upwind of schools, parks and residences on the surface streets
   of Wilmington and West Long Beach -- the exposure happens on feeder streets, not on the freeway, which is the unit our designated-road filter
   (motorway, trunk, hgv=designated) misses and the OSM residential/tertiary ways with truck traffic would catch.
Q2 p.39: HPMS gives totals on major roads and no diesel detail; weigh-in-motion gives class on freeways only; local counts rarely split trucks --
   the same three gaps our TADA/Drakewell stations partly close (class-split counts on 18 stations) and the GDOT AADT corridors do not.
Q3 p.39: minority and high-poverty neighbourhoods bear more than twice the traffic density of the rest of the region, 'in the context of structural
   inequalities, including racial segregation, disinvestment, and declining property values' -- the mechanism Mohai and Saha test; the siting-on
   box's Oath 1 is the Savannah form of it.
Q4 p.42-43: two sustained truck peaks (morning, afternoon), a midday dip at terminal lunch breaks, an afternoon decline as commuter cars rise, a
   rise again after 18:30 as commuters leave; Saturday at half the weekday volume. This is the diurnal shape fig:nightgrid and fig:networkprofile
   should be read against, and it says the residential night exposure (Hu, GS Q4-Q5) begins when the commute ends.
Q5 p.41: port-related diesels were 27 per cent of traffic at the Terminal Island Freeway terminus, 600 per hour at the peak -- the magnitude a
   designated connector carries, against which Brampton Road and Louisville Road heavy shares (TADA) can be placed.
## READING_NOTES GW -- 2026-10-22 (CEAR v1.0.33, turn 26) -- the T2 siting runs read; Lane et al. (2022) re-seeded on infrastructure placement (red86c)

T2 (26 HOLC polygons as units; holc_routes_t2_osm_stdout.txt, native re-analysis holc_routes_t2_reanalysis_stdout.txt). Designated truck roads, 300 m:
D polygons hold the largest route share (0.198) against A 0.096, B 0.054, C 0.062, E 0.100; D minus A+B 0.115 [-0.054, 0.409], Pr 0.90, UNRESOLVED;
D minus A+B+C 0.115, Pr 0.90; D minus all other graded 0.108, Pr 0.89. One polygon carries it: D16 (holc_D_16) lies wholly inside the 300 m band
(route share 1.0); without it the contrast is 0.014 [-0.105, 0.170], Pr 0.59. The share of polygons touched by any designated road is flat across
grades (A 0.33, B 0.25, C 0.25, D 0.38). Driven routes (ORS gate -> I-516): every polygon at 0 -> NO-VARIATION (T1b): the connectors the trucks
actually drive pass no 1937 polygon within 300 m. Block groups with the four communities found (6 units): all contrasts TOO-THIN.
What it says, without a verdict. (1) The 1937 map and today's designated truck network barely meet, and where they do (D16, one E polygon, one A
polygon) the meeting is a limited-access road through the old city, the pattern Lane names for highways built after the 1930s. (2) The driven
connectors run outside the 1937 city, and three of Kait's four communities (Hudson Hill, Woodville, Ogeecheeton) lie outside it too; West Savannah
alone was graded, and graded B. The redlining grade is therefore not the instrument for the communities; what applies to them is the post-1937
record -- the 1939 annexation of Hudson Hill, the port- and war-industry housing (Mutual Fertilizer, Union Bag, shipyard housing), the 1950s terminal
and the connectors -- which has to come from dated municipal sources, not the HOLC file. (3) The pollutant-by-grade gap in the Lane block file
(D 2.4 ppb above the CUA mean, dr table) stands on the block-level NO2 surface and is not explained by designated-route proximity at either grain.
Next reading for D16: its HOLC area description (Mapping Inequality carries the 1937 appraiser text per polygon) names the road that crosses it.
red86c (native, radial re-seed of the Lane excerpt on infrastructure): single-sentence seeds received PageRank 0, so lift is uninformative on a
4-page excerpt (tool note); the radius returned the two paragraphs that matter: p.347 'Because of urban expansion post-1930, the HOLC areas
represent only a subset of the overall present-day urban footprint ... the present-day urban core' and 'Limited-access highways were constructed
almost entirely after the 1930s and were preferentially constructed through Black and brown communities; racial disparities in air pollution
exposure reflect infrastructure placement that occurred both before and after HOLC redlining.' These two sentences are the frame for the Savannah
result: the HOLC map is the 1937 core, the port grew outside it, and the placement question for the four communities is a post-1937 question.
Also p.348: 'Most of the disparities we observe are within grade rather than between grade' -- consistent with our Identity K (72 per cent within).
## READING_NOTES GR -- 2026-10-21 (CEAR v1.0.33, turn 21) -- the turn-20 run read back: nothing ran; the p.33 box read as text

What the paste shows. `git stash pop` left hh_scale_var_decomp.py in conflict ("U", both modified: the v0.1.1 patched copy in the stash against the v0.2
file pushed from the sandbox). Every later python call on that file hit the conflict markers, so the four scale runs, the selftest and the caption
--replace produced no output (findstr printed nothing; met\year_effect_pm25_1002_west.csv still has no base column); hh_pushdoc then reported
'Everything up-to-date' because an unmerged path blocks the commit. Nothing from turn 20 reached the repo from your side except the inventory listing.
The box at p.33 (lines 1305-1316, 'Aggregation admissibility under the screens of \S5'), read from tex_lines_1297_1322.txt: Stage, Note, Oath 1-3,
Note (cross-site pooling), Pigeonholes, Staircase, Status -- the Staircase line is one 900-character sentence carrying twelve intervals; it is the line
that runs past the margin (line 8 of the box) and the 3.0 pt overfull upper part at input line 1316 is this box's closing. Two literal \S5 (box title,
tab:metricaudit caption) violate the secref stylometry. The box already states the day-only rule (Oath 1-2, Status) that fig:westside contradicts; the
F10 numbers belong in it as a fourth Staircase line, which the patch adds (shares are base-independent, so the turn-19 numbers stand).
Still unread this turn: the hu86b and kar86b radius markdowns (pushed by you in turn 19) -- queued for GS with the full-text graph read.
## GY -- 2026-10-22 CEAR v1.0.34 (turn 1, native). Mohai & Saha 2015, *Which came first, people or pollution?* Environ. Res. Lett. 10, 115008 (article; full text in text_lit/repo/literature, 122 KB; the run below is on a paragraph-split excerpt of pp. 16-18, conclusions and the unit-hazard comparison, because the connector truncates files above ~25 KB -- the full-text run is in the cmd block).
Tools: hh_reading_graph.py v0.5.6, tag moh86a, seeds distance-based; unit-hazard coincidence; disparate siting; post-siting demographic change; pre-siting; 20 given terms; --klocal 30 -> 3 pages, 79 candidates, 60 nodes, 11 twin merges, 3 template cliques dropped (methods/distance-based methods kept as the seed; coincidence/unit-hazard/coincidence method kept as the seed; waste/hazardous/hazardous waste dropped), 246 PMI edges, 44 grep-eligible.
Lift: pre-siting 24.0 (one sentence, grep_ok False), distance-based 5.6, unit-hazard coincidence 5.6, using unit-hazard 3.0, method 2.1, longitudinal 1.6; attract 0.91 (two sentences only). Top edges: racial composition--socioeconomic characteristics 2.67; property values--TSDF siting 2.56; property values--significant predictors 2.56; cross-sectional--characteristics 2.27.
hh_reading_radius.py v0.1.1: radius 1.764 (median edge length x 2), 12 phrases in radius, 3 paragraphs (p.16 paras 1-3) cover 10 of 12; pre-siting is in the radius at distance 0 but its only paragraph (p.16 para 4) was not selected because the cover rule stopped at 0.8 -- quoted by hand below (Q3).
Q1 (p.16 para 2). "Mohai and Saha (2006, 2007) demonstrated that its [unit-hazard coincidence] application leads to an underestimation of the degree of racial and socioeconomic disparities around hazardous sites while distance-based methods lead to more reliable results."
Q2 (p.16 para 3). "When applying the unit hazard coincidence method, we found virtually no evidence of either disparate siting or post-siting demographic change. ... In contrast, we found clear support for the disparate siting hypothesis when distance-based methods were applied. ... Hazardous waste TSDFs were sited where white move-out and minority move-in were already occurring, and had been occurring for a decade or two prior to siting for some cohorts of TSDFs."
Q3 (p.16 para 4). "Pre-siting demographic changes have rarely been examined in longitudinal environmental justice analyses. However, our results and those of Pastor, Sadd, and Hipp highlight the need for future studies to examine such changes in neighborhoods at least one to two decades prior to siting."
Q4 (p.17 para 1-2). "the race variables remained statistically significant predictors of TSDF siting in the expected direction in nearly all the siting periods in spite of controlling for mean property values and other socioeconomic characteristics. At the same time, mean property values were found to be statistically significant predictors of TSDF siting only between 1981 and 1995, but not between 1966 and 1980." / "Racial disparities at the time of siting can readily occur when people of color live in highly segregated residential areas that can be targeted for new facilities siting and that may also already have other industrial land uses."
Q5 (p.17 para 4). Saha & Mohai 2005 (Michigan): "little evidence of racial and socioeconomic disparities in facility siting before 1970 ... emerged beginning with the 1970s, strengthened in the 1980s, and declined but persisted after 1990."
Why it matters to the siting-on box: (i) our 300 m route band is the distance-based unit, so our UNRESOLVED (D minus A+B 0.115 [-0.054, 0.409]) is not the unit-hazard artefact Q1 warns of; (ii) Q2-Q3 force a pre-siting series (composition one to two decades before the terminal and the connectors) that the design does not yet hold; (iii) Q5 dates the national pattern: Garden City terminal (1950s-60s) and the connectors predate the post-1970 disparate-siting era, so the Savannah case is the pre-1970 regime where Saha & Mohai found little siting disparity -- Kait's claim must then rest on the 1937-1960 land-use record, not on the national pattern.
Also indexed this turn (no graph run): "2013 Prevalence of wide area impacts downwind of freeways under pre-sunrise stable atmospheric conditions" (Choi et al.) is in text_lit and is the natural next read for S3/S4 (calm-hour stratum, night decay constant).
APA wish (verified against the reference list of the excerpt, article type): Pastor, M., Sadd, J., & Hipp, J. (2001). Which came first? Toxic facilities, minority move-in, and environmental justice. Journal of Urban Affairs, 23(1), 1-21. Saha, R., & Mohai, P. (2005). Historical context and hazardous waste facility siting: Understanding temporal patterns in Michigan. Social Problems, 52(4), 618-648 [the excerpt prints vol. 42; Social Problems vol. 52 is 2005 -- verify before filing]. Elliott, J. R., & Frickel, S. (2013). The historical nature of cities: A study of urbanization and hazardous waste accumulation. American Sociological Review, 78(4), 521-543.
## GZ -- 2026-10-22 CEAR v1.0.34 (turn 2, native). Two readings. (A) Your moh86b full-text run of Mohai & Saha 2015 read back from the repo: 18 pages, 74 nodes, 1106 PMI edges; lift distance-based 6.3, pre-siting 8.2, environmental justice 2.0, longitudinal 1.9; top edges nimby--love canal 4.52, white move-out--minority move-in 4.23, segregated--disparities time 3.36, political clout--lulu 3.31, pre-siting--longitudinal environmental 3.22. The radius run returned ONE paragraph covering 12 of 12 phrases: p.16 of the pdf2txt output has no blank lines, so rule R4 treated the whole page as one paragraph -- the same defect as hu86b (GS, Z6). Fixed this turn: hh_reading_radius.py v0.1.2, rule R4b (see METHOD GZ); the cmd block reruns moh86b under it.
(B) Choi, He, Barbesant, Kozawa, Mara, Winer & Paulson (2013). Prevalence of wide area impacts downwind of freeways under pre-sunrise stable atmospheric conditions. Atmospheric Environment, 62, 318-327 (article). Status: excerpt of pp. 1-6 (abstract, introduction, methods, meteorology, section 3.2) -- the connector truncates the 52 KB text; the full-text run is in the cmd block. hh_reading_graph.py tag cho86a, seeds stable; pre-sunrise; dilution rate; plume length; wind speed; 20 given terms -> 6 pages, 56 nodes, 221 PMI edges, 43 grep-eligible; lift plume length 15.1 (one sentence), dilution rate 7.5, daytime 3.0, stable 2.6, pre-sunrise 2.0; top edges dilution rate--daytime 2.65, upwind--background concentrations 2.32. hh_reading_radius.py v0.1.2: radius 1.920, 6 phrases, 2 of 16 paragraphs (R4b split the six dense pages into 16) cover 5 of 6.
Q1 (p.1 abstract). "Plume lengths were measured to be 2 km or more with a dilution rate coefficient about a factor of ten lower than commonly observed for daytime. An average of 39 and 19% (plus or minus 8-9%) of freeway plume peak concentrations of UFP remained 500 and 1500 m downwind."
Q2 (p.1 highlights). "Dilution rate coefficients in stable atmospheres are less than a tenth of daytime."
Q3 (p.4). "a running low 25% quantile method was applied to remove the local impacts of individual high-emission vehicles encountered on a transect. The window sizes ... were 53 s when the distance from a freeway was farther than 1 km, 31 s for distances ... between 300 m and 1 km, and 3 s within 300 m."
Q4 (p.5). "The daily mean wind speeds were less than 1 m per second for all four transects indicating calm and stable conditions during the pre-sunrise period." / "the gradient was slightly positive for all transects representing slightly stable conditions."
Q5 (p.5). "UFP concentrations farther than 1 km downwind decay much more slowly and are often gradually stabilized above the upwind background concentrations. This observation suggests that freeway emissions might increase the background concentrations in the downwind areas by up to 10-30% of the peak concentrations."
Q6 (p.5). "Truck flows accounted for a small fraction of the total traffic flows, falling in a similar range for all transects (2.4-6%, PeMS)." -- the Savannah corridors run 5 to 21 per cent heavy (drakewell), so the Choi decay constants are a lower bound on the diesel-weighted reach here.
Why it matters: Q1-Q2 give S6 (night dilution one tenth of day; 39 and 19 per cent at 500 and 1500 m) as a prior for the night-to-day ratio of the corridor increment at the 1002 and 0021 receptors; Q4 confirms S3 (calm hours below 1 m per second are their own stratum) from a second study; Q5 is new and binding: the "background" of Model C must be the upwind-conditioned value (S5), because the downwind background is itself raised by the corridor, so the GN withdrawal of the local-share reading stands and the background-regime probability (0.941 at lag 1) is to be re-graded under S5; Q3 supplies a filter for the receptor's own transient spikes (candidate, not implemented).
APA wish (verified from the excerpt's own citations, articles): Zhu, Y., Kuhn, T., Mayo, P., & Hinds, W. C. (2006). Comparison of daytime and nighttime concentration profiles and size distributions of ultrafine particles near a major highway. Environmental Science & Technology, 40(8), 2531-2536. Polidori, A., Fine, P. M., White, V., & Kwon, P. S. (2009). Pilot study of high-performance air filtration for classroom applications. Indoor Air, 19(5), 420-428 [cited for the 50 per cent within 1.5 km figure; verify the attribution before filing]. Brugge, D., Durant, J. L., & Rioux, C. (2007). Near-highway pollutants in motor vehicle exhaust: A review of epidemiologic evidence of cardiac and pulmonary health risks. Environmental Health, 6, 23.
## HA -- 2026-10-22 CEAR v1.0.34 (turn 3, native). (A) Read back from your turn-2 run: cho86b full text (Choi 2013) -- radius 0.988, 14 phrases, 4 of 79 paragraphs cover 14 of 14 under R4b (R4b works on the full pdf2txt output: 79 paragraphs where v0.1.1 would have given 10 pages); moh86b under R4b -- 3 of 135 paragraphs cover 11 of 12, in place of the one-paragraph result; hu86b under R4b -- 1 of 91 paragraphs covers 5 of 5 (the seed phrases of that run all sit in the abstract, so one paragraph is the honest answer there; the hu86c run with the paper's own phrases is the reading of record).
(B) Giuliano, G., Linder, A., and colleagues, METRANS (2022). Environmental Plans and Freight Movement at the San Pedro Bay Ports: A Quick Strike Analysis (report; excerpt pp. 37-40, SCIG case and Findings; the connector truncates part 1). hh_reading_graph.py tag spb86a: thin by construction -- each seed sits in one sentence of a four-page policy excerpt, so the seeds take lift 63 with no PMI edges to them and the given terms rank at zero; the graph is uninformative and is recorded as such, the radius run (1.439, 4 phrases, 4 of 18 paragraphs) is what carries the reading.
Q1 (p.37). The SCIG EIR "contained flawed methods for measuring the SCIG facility's impacts on air quality, GHG, noise, and traffic. These methods focused on average impacts of the facility's 24/7 operations without considering the unique impact of pollution during the night."
Q2 (p.37). SCAQMD: "The port failed to provide sufficient information to support its emissions calculations and modeling thus depriving the public of the ability to provide informed comment."
Q3 (p.39). "The more distributed nature of the drayage trucking sector and the number of actors involved make coordination more problematic. As a result, trucking is forced to react to rules established elsewhere even it largely bears the burden of cost."
Q4 (p.39-40). "Technology is not enough and Performance Metrics Matter ... clearly defined measurements of success need to be established from the outset and agreed upon by the parties involved ... Articulating the purpose of programs and establishing benchmarks for success help to eliminate conflicts at the time of assessment."
Why it matters: Q1 is the legal precedent for the night-reach box (S3-S6): a Superior Court found an EIR defective for averaging over the night; Q4 is the planning-side statement of our own "rules before runs" and of the grading rule; Q2 is the standard the preliminary analysis must itself meet (every figure's inputs and stdout in the repo). Q3 bears on the heavy-count year effects: drayage volume responds to rules set elsewhere (gate hours, appointment systems), so a station-level year shift in heavy counts has candidate causes outside the road -- which is why F10j asks total and share before any attribution.
APA wish (verified from the excerpt's reference list; report and article): Giuliano, G., & Linder, A. (2013). Regulation and response at the San Pedro Bay Ports (METRANS Project 08-06). METRANS Transportation Center. Ahl, C., Frey, E., & Steimetz, S. (2016). The effects of financial incentives on vessel speed reduction: Evidence from the Port of Long Beach Green Flag Incentive Program. Maritime Economics & Logistics, 19(4), 601-618. Matsuoka, M. M. (n.d.). Democratizing planning: How communities are raising their voices to transform the I-710 corridor project. The California Endowment [report; verify year before filing].
## HB -- 2026-10-23 CEAR v1.0.34 (turn 4, native). No new paper this turn; the reading is of the project's own code and tables, under directive 10 (inventory before code). hh_drakewell_compact.py v0.1.1 (repo): heavy = F8..F13 (FHWA classes, four-axle single-trailer and above), total = all vehicles, weekdays only, windows summer24 / ctrl25 / pre26 / post26 beside "none"; so the F10g heavy series is the F8-13 weekday sum per week, and its boundary with F6/F7 is where a classifier moves mass. met/tada_class_share_v1.csv (repo, 18.6 KB, read whole): per site and quarter the truck class shares F4..F10, trucks per weekday, and a class_jump flag against the previous quarter. Reading queue unchanged: Choi 2013 pp. 7-10 (sections 3.3-3.5, decay rates by size) when a part file or a page-ranged pdf2txt exists; Zhou & Levy 2007 still outstanding.
## HC -- 2026-10-23 CEAR v1.0.34 (turn 5, native). Marine Cadastre (2026, July 31). Automatic Identification System broadcast points data dictionaries (reference document, two pages; text in text_lit, read whole). hh_reading_graph.py tag aisdd86a, seeds null allowed; valid domain; status; sog; base_date_time -> 2 pages, 37 nodes; lift status 5.1, sog 2.5, integer 1.8; top edges sog--knot, sog--speed over ground 2.40, status--integer 1.99. hh_reading_radius.py 1.643, 7 phrases, 1 of 4 paragraphs covers 7 of 7 (a two-page reference table: one paragraph is the honest answer).
Q1 (p.1). "This data dictionary pertains to point data from 2018 to 2024." Columns MMSI, BaseDateTime, LAT, LON, SOG (knots, Float), VesselType (Integer short), Status (Integer short), TransceiverClass.
Q2 (p.2). "This data dictionary pertains to point data from 2025 to present." Columns mmsi (int32, not null), base_date_time (datetime64, not null), longitude, latitude (double, not null), sog ("0 to 99.9", null allowed, float), vessel_type ("1 to 1024, applicable lookup table required", null allowed), status ("1 to 14", null allowed), transceiver ("A | B").
Why it matters: hh_ais_bulk_v02.py reads with usecols restricted to the 2018-2024 names, so every 2025 or 2026 daily file yields no BaseDateTime column and the clip exits before the first row; ctrl25, pre26 and post26 -- three of the report's four vessel windows -- cannot be reduced by the tool as pushed. The 2024 heartbeat (ais2024_stdout.txt.hb, three "END exit 1" on 2026-10-19) is a separate failure: E:\ais_tmp is the scratch root (rule Z2) and the drive was unplugged, so the run died at os.makedirs. Two consequences: Z4 (schema map) in METHOD HC, and the SOG rule U3 is reread -- in 2025+ the not-available sentinel 102.3 is gone and sog is null instead, which U3 already treats as "unknown unless Status 1 or 5", so U3 holds without change; the status domain "1 to 14" means 0 (under way using engine) is absent from the 2025 dictionary, and the hotel rule relies only on 1 and 5, so it holds too.

## HE -- 2026-10-23, CEAR v1.0.34 turn 7 (native). Bertrand, Duflo and Mullainathan (2004), "How much should we trust differences-in-differences estimates?", Quarterly Journal of Economics 119(1), 249-275. Article.
Text: text_lit/repo/literature/2004 How much should we trust differences-in-differences estimates.txt (74 KB; the connector truncates at ~25 KB, so the run is on pp. 1-10, written to bertrand2004_dd_serialcorr_excerpt.txt and labelled as such; the full-text run is in the cmd block). Prior pass: lit86a batch (no seeds, no radius).
hh_reading_graph.py tag bdm86a, seeds serial correlation; block bootstrap; placebo laws; rejection rate; collapse; 20 given terms, klocal 30 -> 66 nodes, 355 PMI edges; lift block bootstrap 27.9 (one sentence), collapse 10.8, placebo laws 7.4; top edges arbitrary variance-covariance--variance-covariance matrix 3.88, empirical distribution--Carlo study 3.25, overrejection--state-year cells 3.07, grouped error--error terms 3.07. One template clique dropped (Current Population Survey).
hh_reading_radius.py radius 1.359, 10 phrases, 2 of 47 paragraphs cover 8 of 10: the abstract carries the whole radius set (R5 picks it first and stops), so the rule-bearing paragraphs below were read directly after the radius run and are marked (direct).
Quotes.
Q1 (p.1, radius): "These conventional DD standard errors severely understate the standard deviation of the estimators: we find an 'effect' significant at the 5 percent level for up to 45 percent of the placebo interventions."
Q2 (p.1, radius): "Econometric corrections that place a specific parametric form on the time-series process do not perform well. Bootstrap (taking into account the autocorrelation of the data) works well when the number of states is large enough."
Q3 (p.1, radius): "one correction that collapses the time series information into a 'pre'- and 'post'-period and explicitly takes into account the effective sample size works well even for small numbers of states."
Q4 (p.3, direct): "Three factors make serial correlation an especially important issue ... fairly long time series ... highly positively serially correlated ... the treatment variable changes itself very little within a state over time."
Q5 (p.7, direct): autocorrelations of the state-year residuals 0.51, 0.44, 0.33, declining "much less rapidly than one would expect if the data generating process was a simple AR(1)."
Q6 (p.10, direct): "Because we sample entire state vectors, this preserves the within-state autocorrelation of outcomes."
Q7 (p.9, Table II, direct): placebo rejection 0.675 micro OLS; 0.44 clustered at state-year; 0.435 aggregated to state-year; 0.05 when the laws are serially uncorrelated; AR(1) rho 0.8 gives 0.373, rho 0 gives 0.053.
What it binds in this project.
B1 Our day-block bootstrap is the "sample entire vectors" design of Q6, applied to days; it is right only if the dependence that matters lives within a day. The adjacent-week rho reported by hh_ais_pm_2023 (0.006, -0.032) is the diagnostic that it does; the Drakewell weekly series (F10g, four-week blocks) have no such diagnostic printed -- owed.
B2 Q4's third factor is ours exactly: the 2025-against-2024 contrast is a treatment that "changes very little within a station", so the SUPPORTED_NEG grades of F10j are the kind of grade BDM show to be over-produced unless the block is at least as long as the dependence. The placebo-date grid (hh_placebo_tau.py) is the BDM placebo-law test and stays the size check for every year or window contrast.
B3 Q3 is the fallback when clusters are few: collapse to pre and post with the t adjusted for the number of clusters, not the number of hours. For the three-road receptor response the clusters are days (hundreds), so the joint block bootstrap (Q2) is admissible; for a two-season contrast at one station the clusters are weeks within season and Q3 governs.
B4 Q2 against our own A2: a hierarchy over three road estimates that share every receptor hour is a parametric form placed on dependence that the data never licensed; it is retired (METHOD HE).
APA acquisition (verified against this paper's own citations; articles unless marked): Donald, S. G., and Lang, K. (2001). Inference with difference in differences and other panel data (working paper, later Review of Economics and Statistics 2007); Moulton, B. R. (1990). An illustration of a pitfall in estimating the effects of aggregate variables on micro units. Review of Economics and Statistics, 72(2), 334-338; Wooldridge, J. M. (2003). Cluster-sample methods in applied econometrics. American Economic Review, 93(2), 133-138.

## HF -- 2026-10-23, CEAR v1.0.34 turn 8 (native). Driscoll, J. C., and Kraay, A. C. (1998). Consistent covariance matrix estimation with spatially dependent panel data. Review of Economics and Statistics, 80(4), 549-560. Article.
Text: text_lit/repo/literature/1998 Consistent Covariance Matrix Estimation with Spatially Dependent Panel Data.txt (74 KB; connector-truncated to pp. 1-6, written to driscoll1998_spatialpanel_excerpt.txt with JSTOR boilerplate and OCR-broken equations removed; the full-text run is in the cmd block). Prior pass: lit86a batch only; the tab:assump CR1/DK3 row already cites this paper.
hh_reading_graph.py tag dk86a, seeds cross-sectional average; spatial dependence; Newey and West; bandwidth; factor structure; 18 given terms, klocal 30 -> 69 nodes, 557 PMI edges; lift bandwidth 19.2 (one sentence), factor structure 8.1, cross-sectional average 5.4, spatial dependence 3.6, cross-sectional dependence 3.3; top edges asymptotic approximation--finite samples 2.93, cross-sectional dependence--factor structure 2.35. Clique kept under protection: bartlett;bandwidth;autocovariances.
hh_reading_radius.py radius 1.493, 10 phrases, 2 of 15 paragraphs cover 9 of 10 (p.5 Random Fields and p.5 Results).
Quotes.
Q1 (p.2, abstract): "Standard techniques that fail to account for this dependence will result in inconsistently estimated standard errors."
Q2 (p.4): "If we define an R x 1 vector of cross-sectional averages ... we can identify the model using only the R x 1 vector of cross-sectional averages of the moment conditions ... the size of the cross-sectional dimension is no longer a constraint."
Q3 (p.5, radius): "we only require the dependence between e_it and e_jt-s to be small when s is large, for any value of i and j ... it will not preclude canonical forms of cross-sectional dependence, such as factor structures in which cross-sectional units may be equicorrelated in a given time period."
Q4 (p.5, radius): "the covariance matrix estimator is precisely the standard Newey and West (1987) ... estimator, applied to the sequence of cross-sectional averages"; Bartlett weights w(j, m(T)) = 1 - j/(m(T) + 1), bandwidth m(T) = O(T^(1/4)).
Q5 (p.6): "the presence of even relatively moderate spatial dependence is sufficient to impart substantial biases into standard error estimators that do not take the spatial dependence into account ... these estimators perform quite poorly and tend to produce spuriously small standard error estimates."
Q6 (p.6, DGP): e_it = lambda_i f_t + v_it, f_t = rho f_t-1 + u_t -- a common factor with its own persistence, which is the shape of a corridor's shared traffic rhythm seen from three count stations.
What it binds in this project.
D1 Our J2 equal-weight mean over roads IS the Driscoll-Kraay cross-sectional average; the three roads need no estimated 3 x 3 covariance and no exchangeability (Q2, Q3). A2's hierarchy is therefore doubly retired: not only unlicensed, unnecessary.
D2 What remains after averaging is purely temporal dependence (Q4), and the bandwidth rule gives the block length: at T about 700 days, T^(1/4) about 5.1 days -> the week is the shortest admissible block. Rule J5 follows from Q4, not from taste.
D3 Q5 is the turn-7 result in advance: day-block placebo size 0.195-0.280 is the "spuriously small standard error" of an estimator whose unit is shorter than the factor's persistence (Q6).
D4 The Drakewell weekly contrasts (F10g-F10k) average nothing across stations and so have no DK protection; each station's four-week block must itself exceed the station's dependence -- the adjacent-block autocorrelation diagnostic (B1, HE) is now owed twice.
APA acquisition (verified against this paper's own references; articles): Newey, W. K., and West, K. D. (1987). A simple, positive semi-definite, heteroskedasticity and autocorrelation consistent covariance matrix. Econometrica, 55(3), 703-708. Andrews, D. W. K. (1991). Heteroskedasticity and autocorrelation consistent covariance matrix estimation. Econometrica, 59(3), 817-858. Conley, T. G. (1999). GMM estimation with cross sectional dependence. Journal of Econometrics, 92(1), 1-45 (cited by DK as Conley 1994 working paper; the 1999 article is the primary document).

## HG -- 2026-10-23, CEAR v1.0.34 turn 9 (native). Rubin, D. B. (1981). The Bayesian bootstrap. Annals of Statistics, 9(1), 130-134. Article.
Text: text_lit/repo/literature/1981-Bayesian-bootstrap_searchable_v1.txt (16.8 KB, whole file fits the connector; the OCR is poor -- "Hayesian buustcap" -- so a cleaned transcription was written to rubin1981_bayesian_bootstrap_cleaned.txt, sentence by sentence against the OCR, and the run is on that; the cleaned text is a reading aid, not a source). No prior pass of any kind: this foundational paper for the project's LF rule had never been through the tools.
hh_reading_graph.py tag rub86a, seeds posterior distribution; model assumptions; gaps; Dirichlet; smooth; 18 given terms, klocal 30 -> 61 nodes, 252 PMI edges; lift Dirichlet 9.3, gaps 5.3, uniform 3.9, smooth 2.9, model assumptions 2.4. hh_reading_radius.py radius 1.603, 7 phrases, 2 of 9 paragraphs cover 7 of 7 (p.4 Theory; p.5 Discussion).
Quotes.
Q1 (p.1): "neither method is a true bootstrap procedure yielding inferences unaided by external assumptions."
Q2 (p.2): "the BB simulates the posterior distribution of the parameter, whereas the bootstrap simulates the estimated sampling distribution of a statistic ... the BB generates likelihood statements about parameters rather than frequency statements about statistics."
Q3 (p.4, radius): "the BB which assigns one gap to each xi is simulating the posterior distribution of theta ... under the improper prior proportional to the product of the inverse thetak."
Q4 (p.4): "is it reasonable to use a model specification that effectively assumes all possible distinct values of X have been observed? Both the BB and the bootstrap operate under this assumption."
Q5 (p.5, radius): "is it reasonable to assume a priori independent parameters, constrained only to sum to 1, for these values? If two values of X are 'close' isn't it often realistic to assume that the associated probabilities of their occurrence should be similar? Shouldn't the parameters be smoothed in some way?"
Q6 (p.5): "there are no general data analytic panaceas that allow us to pull ourselves up by our bootstraps."
What it binds in this project.
R1 Our block bootstrap over weeks IS a model (Q1, Q3): the resampled units are the "distinct values", assumed exhaustive and exchangeable with Dirichlet(1,...,1) weights. Q4 is the tail warning: a season with few weeks (ctrl25, 11; post26, about 9) has a posterior that cannot reach outside what those weeks showed; its wide intervals are honest but its tails are too short. Rule written, not implemented: a window with fewer than 15 blocks is reported with its block count beside the grade.
R2 Q5 is the dependence problem in Rubin's own words: adjacent weeks are "close" and their weights should be smoothed, which is what a longer block or a tapered (Bartlett) block does -- the DK bandwidth and Rubin's smoothing are the same instruction from two sides.
R3 Q2 settles the grading language: J2's Pr(mean > 0) over block draws is a posterior statement about beta under the exchangeable-blocks model; J6's p_cal is a frequency statement about the statistic under a placebo world. The manuscript's tab:programme rule grades posteriors; p_cal is admitted as the size check that Q1 demands of any bootstrap, not as a second posterior. The v4 line keeps the two apart.
R4 Q6 against our turn-8 expectation that the week block alone would repair the size: it could not, because the defect was in the placebo model (wrong-weekday world), and no resampling unit repairs a wrong null (METHOD HG).
APA acquisition (verified against the paper's references; articles): Efron, B. (1979). Bootstrap methods: another look at the jackknife. Annals of Statistics, 7(1), 1-26. Miller, R. G. (1974). The jackknife -- a review. Biometrika, 61(1), 1-15.

## HH -- 2026-10-23, CEAR v1.0.34 turn 10 (native). Barkjohn, K. K., Gantt, B., and Clements, A. L. (2021). Development and application of a United States-wide correction for PM2.5 data collected with the PurpleAir sensor. Atmospheric Measurement Techniques, 14(6), 4617-4637. Article.
Text: text_lit/repo/literature/2021 Development and application of a United States-wide correction for PurpleAir PM2.5 data.txt (107 KB; connector-truncated to pp. 1-5, written to barkjohn2021_purpleair_correction_excerpt.txt with reference lists and figure cross-references removed; the full-text run is in the cmd block). Prior pass: lit86a batch only, although the manuscript's correction basis (tab:basis, fig:femrecon) rests on this paper.
hh_reading_graph.py tag bark86a, seeds collocation; relative humidity; T640; channel A and B; 24 h average; 20 given terms, klocal 30 -> 62 nodes, 269 PMI edges; lift channel A and B 17.2, relative humidity 17.2 (each one or two sentences in the excerpt), T640 7.8, collocation 3.3, 24 h average 2.4. hh_reading_radius.py radius 1.951, 5 phrases, 3 of 13 paragraphs cover 4 of 5.
Quotes.
Q1 (p.1): "the raw data from PurpleAir sensors overestimate PM2.5 concentrations by about 40 % in most parts of the US ... adding a relative humidity term further reduces the bias ... The final PurpleAir correction reduces the root mean square error (RMSE) of the raw data from 8 to 3 ug m-3, with an average FRM or FEM concentration of 9 ug m-3."
Q2 (p.3, radius): "without information on local sources of PM2.5, it can be unclear how far away is acceptable for a 'collocation' since areas with more localized sources will need to be closer to the reference monitor to experience similar PM2.5 conditions."
Q3 (p.4, radius): "The 24 h averages represent concentrations from midnight to midnight local standard time ... The use of 24 h averages also benefits from ... avoidance of the variability in short-term (1 min to 1 h) pollutant concentrations."
Q4 (p.4, radius): "10 FEMs had ratios greater than 1.1, up to 1.3 (41 % of monitors), and these were all Teledyne T640 or T640x devices."
Q5 (p.5): "data were considered valid if the difference between channels A and B was less than 5 ug m-3 or 61 %."
What it binds in this project.
K1 Q3 is a direct limit on the hourly foundation: the US-wide correction was fitted and validated on 24 h means; its RMSE of 3 ug m-3 is a daily figure, and the hourly corrected anomaly we regress carries an error that the paper never measured. An hourly beta of 0.07 ug m-3 per sd of count sits an order of magnitude below the daily RMSE of the instrument's own correction. Rule written, not implemented: every hourly beta is stated beside the corrected sensor's hourly error, which must be estimated from the AQS T640 at 1002 (common hours) before any hourly grade is stated.
K2 Q4: our regulatory receptor at 13-051-1002 is a T640, the instrument class the paper flags at ratios up to 1.3 against FRM; tab:femrecon's FEM row inherits this and must carry the flag.
K3 Q2 against our receptor siting: og, hh and wv are not collocations and have local sources by design; the correction removes the RH and optical bias, not the siting difference, so the three receptors' anomalies are comparable to each other only after the hour x month x weekend cell (J8), not before.
K4 Q5 is the A-B channel rule; whether hh_hourly_v2.csv was built under it is to be verified against hh_purpleair_* in the repo (owed; not asserted).
APA acquisition (verified against the excerpt's citations; articles): Tryner, J., et al. (2020). Laboratory evaluation of low-cost PurpleAir PM monitors and in-field correction using co-located portable filter samplers. Atmospheric Environment, 220, 117067. Malings, C., et al. (2020). Fine particle mass monitoring with low-cost sensors: corrections and long-term performance evaluation. Aerosol Science and Technology, 54(2), 160-174.

## HI -- 2026-10-23, CEAR v1.0.34 turn 11 (native). Lane, H. M., Morello-Frosch, R., Marshall, J. D., and Apte, J. S. (2022). Historical redlining is associated with present-day air pollution disparities in U.S. cities. Environmental Science and Technology Letters, 9(4), 345-350. Article (letter).
Text: 2022_lane_redlining_excerpt.txt (pp. 345-348, 6 KB; the excerpt is the only Lane text in the repo -- the full-text file under the Lane title is a mislabelled duplicate of the 2022 ES&T editorial, see MISLABEL_NOTE_2022_redlining.md). Prior passes: red86c on the shorter excerpt_b; lit86a on the mislabelled file (void for Lane).
hh_reading_graph.py tag lan86a, seeds HOLC grade; within grade; intraurban; population-weighted mean; primary roadways; 20 given terms, klocal 30 -> 55 nodes, 217 PMI edges; lift population-weighted mean 14.3, primary roadways 14.3 (single sentences), intraurban 2.6, HOLC grade 2.5, within grade 2.3. hh_reading_radius.py radius 2.183, 6 phrases, 3 of 9 paragraphs cover 5 of 6 (pp. 345, 347, 348).
Quotes.
Q1 (p.345): "pollution levels have a consistent and nearly monotonic association with HOLC grade, with especially pronounced (>50%) increments in NO2 levels between the most (grade A) and least (grade D) preferentially graded neighborhoods."
Q2 (p.346): "NO2 is a relatively short-lived, localized pollutant ... In contrast, PM2.5 varies more on a regional scale because it has an atmospheric lifetime of days to weeks."
Q3 (p.347, radius): "the portion of people living near railroads and primary roadways increases monotonically by HOLC grade. Limited-access highways were constructed almost entirely after the 1930s and were preferentially constructed through Black and brown communities."
Q4 (p.347, radius): "adjusted statistics that hold constant for city-to-city differences in air pollution and therefore reveal only within-urban disparities: the difference between census block levels and the corresponding urban PWM."
Q5 (p.348, radius): "Most of the disparities we observe are within grade rather than between grade; historical redlining is only one of many racially discriminatory policies."
What it binds in this project -- and the answer to TL's question.
L1 Scope as it stands: the manuscript's siting-on box (M1, M2; Mohai and Saha 2015) and the redlining citations frame the receptors historically, but no analysis in the repo stratifies any air-quality quantity by HOLC grade: no HOLC geometry, no grade column, no between-grade contrast (code search for HOLC and redlin returns nothing; the cmd block's grep settles it on the TeX). The redlined-against-not comparison of air quality and drayage traffic has NOT been made. It is in scope by the project's thesis (freight logistics x urban planning x EJ) and is now entered as a designed test, not asserted as done.
L2 Q2 and Q4 fix the design: PM2.5 is regional, so the between-neighbourhood quantity must be an intraurban difference against a reference (Tybee is our PWM analogue, rule E3), and the response to drayage must be the part of exposure that follows the corridor's week (the weekly-cycle amplitude the hourly foundation exposed), not the hourly beta that the J-rules left unresolved.
L3 Q3 is the siting chain for Garden City and West Savannah: terminal, connectors and I-516 are post-1930 infrastructure; HOLC grade of the receptors' blocks is a 1930s fact that precedes them (M2's pre-siting composition series is the same requirement from the other side).
L4 Q5 is the caution: with three receptors in at most two or three grades, a between-grade contrast is a contrast of neighbourhoods, and the within-grade variation Lane et al. find dominant cannot be seen with n = 3; the honest unit is the receptor, the grade is a label on it, and the HOLC comparison is descriptive (D14) until more receptors exist (PurpleAir census of the west side -- fig:gaqresolution's hours-with-2-values test already bounds what the public map can add).
Acquisition (index entry, not fetched): Mapping Inequality, University of Richmond Digital Scholarship Lab -- Savannah, GA HOLC area polygons with grades (GeoJSON); Lane et al. 2022 full text (ES&T Letters, open access). APA, articles: Nardone, A., Casey, J. A., Morello-Frosch, R., Mujahid, M., Balmes, J. R., and Thakur, N. (2020). Associations between historical residential redlining and current age-adjusted rates of emergency department visits due to asthma across eight cities in California. Lancet Planetary Health, 4(1), e24-e31. Nelson, R. K., Winling, L., et al. Mapping Inequality: Redlining in New Deal America (dataset; verify edition and access date on fetch).

## HJ -- 2026-10-23, CEAR v1.0.34 turn 12 (native). deSouza, P., and Kinney, P. L. (2021). On the distribution of low-cost PM2.5 sensors in the US: demographic and air quality associations. Journal of Exposure Science and Environmental Epidemiology, 31(3), 514-524. Article.
Text: text_lit/repo/literature/2021 distribution of low-cost PM2.5 sensors in the US Demographic and air quality associations.txt (49 KB; connector-truncated to pp. 2-7, written to desouza2021_sensor_distribution_excerpt.txt; full-text run in the cmd block). Prior pass: lit86a batch only.
hh_reading_graph.py tag des86a, seeds census tracts; regulatory monitors; siting; poverty; hotspots; 20 given terms, klocal 30 -> 51 nodes, 113 PMI edges; lift poverty 5.3, hotspots 3.0, siting 2.7, attainment 1.8, regulatory monitors 1.8. hh_reading_radius.py radius 1.977, 8 phrases, 4 of 7 paragraphs cover 8 of 8.
Quotes.
Q1 (p.2): "Census tracts with low-cost sensors were higher income more White and more educated than the US as a whole and than tracts with regulatory monitors."
Q2 (p.3, radius): "relative to non-attainment counties, regulators in attainment counties tend to site new reference monitors away from pollutant hotspots ... the avoidance of pollution hotspots in attainment areas when siting a new monitor, is offset if the area is polluted and higher income, or if the area is polluted and majority White."
Q3 (p.3, radius): "intermittent regulatory monitoring, especially in already nonattainment areas with a high concentration of certain industries, results in strategic responses by industry to pollute more on unmonitored days."
Q4 (p.4): "these designations are user-reported they may not all be accurate" (indoor against outdoor) and "they provide important 'indicative' PM2.5 concentrations, which can be used to detect trends in pollution and identify hotspots."
Q5 (p.7, radius): PurpleAir tracts against EPA-monitor tracts -- poverty 12.7 against 20.0 per cent, non-White 36.4 against 39.3, income per capita 41,329 against 26,346 dollars.
What it binds in this project.
S1 Q2 is the siting history of 13-051-1002 and of the closed west-side FRM sites (Market St 0017, Mercer 0091; met/aqs_westside_v1.csv): Chatham is an attainment county, so the paper's finding predicts exactly the pattern tab:femrecon records -- the regulatory receptor stands away from the corridor and the west-side sites were closed. The 58.10 network-plan request in the manuscript's actionable form has its literature warrant here.
S2 Q1 and Q5 invert for Harambee House's network: og, hh and wv are the counter-case to the national pattern (97 per cent people of colour, 75.5 per cent below the poverty line), which is the point of the community half of the data and the reason their data quality (K4, K5) must be established by the project and not assumed from the sensor's reputation.
S3 Q3 is a design note for the port-shutdown windows: if monitoring is intermittent and industry responds to it, the pre26-post26 contrast must not be read as a pure traffic contrast; this is already D14 but now with a mechanism named by the literature.
S4 Q4 against Hudson Hill's A-B agreement of 0.398: an indoor period, a blocked channel or a moved sensor are the paper's and Barkjohn's candidate causes; the hourly series itself will show which (a step in |A - B| dates a blockage; a drop in variance dates an indoor period). Diagnostic queued, not run.
APA acquisition (verified against the excerpt's citations; articles): Grainger, C., and Schreiber, A. (2019). Discrimination in ambient air pollution monitoring? AEA Papers and Proceedings, 109, 277-282. Sullivan, D. M., and Krupnick, A. (2018). Using satellite data to fill the gaps in the US air pollution monitoring network. Resources for the Future working paper 18-21 (working paper, not an article).

## HK -- 2026-10-23, CEAR v1.0.34 turn 13 (native). Ottinger, G. (2010). Buckets of resistance: Standards and the effectiveness of citizen science. Science, Technology, and Human Values, 35(2), 244-270. Article.
Text: text_lit/repo/literature/2009 Buckets of Resistance Standards and the Effectiveness of Citizen Science.txt (67 KB; the filename year is 2009, the article is 2010; connector-truncated to pp. 1-12, written to ottinger2010_buckets_excerpt.txt; full-text run in the cmd block). Prior pass: lit86a batch only; cited in the manuscript as ottinger2010.
hh_reading_graph.py tag ott86a, seeds standards; boundary-bridging; boundary-policing; spikes; twenty-four-hour; 20 given terms, klocal 30 -> 53 nodes, 203 PMI edges; lift twenty-four-hour 10.5, spikes 4.2, boundary-policing 3.0, boundary-bridging 2.9, standards 2.7. hh_reading_radius.py radius 1.981, 10 phrases, 3 of 10 paragraphs cover 9 of 10.
Quotes.
Q1 (p.1): "standards serve a boundary-bridging function that affords bucket monitoring data a crucial measure of legitimacy among experts ... standards simultaneously serve a boundary-policing function, allowing experts to dismiss bucket data as irrelevant to the central project of air quality assessment."
Q2 (p.2, radius): "Regulators' routine monitoring strategies focused on producing data about the average concentrations of toxic chemicals over long periods to compare to ambient air standards. Activists, however, measured short-term spikes."
Q3 (p.6): "the environmental justice movement in particular contests standards for statistical significance in epidemiological studies that systematically thwart fenceline communities' efforts."
Q4 (p.10-11, radius): "One twenty-four-hour sample is taken every sixth day ... Data from these 'event samples,' however, are not compared to Louisiana's ambient air standards."
What it binds in this project.
O1 Q1 is the project's own position stated from outside: the manuscript's weekly, hourly and A-B rules are standards borrowed from the regulatory side (Barkjohn's channel rule, the FEM pairing, the NAAQS 24 h averaging) and applied to the community network so that its data bridge the boundary; the same rules police it -- Hudson Hill's channel failures and coverage gaps are exactly what an expert would use to dismiss the series. The project's answer is to apply the rule itself, print the kept share, and keep the series beside the rule (K5), which is Ottinger's "standards as a resource for citizens".
O2 Q2 and Q4 are the hourly foundation's situation in reverse: our finest quantity is the hourly response, which the regulatory record (24 h FEM averages, the T640 at 1002) cannot see, and K1 shows the sensor correction was itself validated at 24 h. The night-reach box (S3-S6) is the manuscript's "event sample" -- the quantity a 24 h standard does not compare.
O3 Q3 is a caution on the project's own grading rule: tab:programme's 0.975 threshold is a standard of proof, and a threshold applied to three receptors and fifty weeks of Hudson Hill thwarts the community series by construction; the rule is kept, and the detectable limit is printed beside every unresolved grade (the weekly-cycle line states 0.3-0.6 ug m-3).
APA acquisition (verified against the excerpt's citations; articles and books): Corburn, J. (2005). Street Science: Community Knowledge and Environmental Health Justice. MIT Press (book; in the corpus). O'Rourke, D., and Macey, G. P. (2003). Community environmental policing: Assessing new strategies of public participation in environmental regulation. Journal of Policy Analysis and Management, 22(3), 383-414. Star, S. L., and Griesemer, J. R. (1989). Institutional ecology, 'translations' and boundary objects. Social Studies of Science, 19(3), 387-420.

## HL -- 2026-10-23, CEAR v1.0.34 turn 14 (native). Corburn, J. (2005). Street Science: Community Knowledge and Environmental Health Justice. MIT Press. Book; Introduction, pp. 14-19 (part1 of the split text, connector-truncated; the excerpt file corburn2005_streetscience_intro_excerpt.txt holds the Introduction's argument paragraphs; the full-text run is in the cmd block). Prior pass: lit86a batch only; cited in the manuscript as corburn2005.
hh_reading_graph.py tag cor86a, seeds co-produced; local knowledge; deficit model; scale up; place; 15 given terms, klocal 30 -> 45 nodes, 70 PMI edges; lift deficit model 9.5, scale up 9.5, co-produced 5.8, local knowledge 2.4, place 2.1; clique kept under protection: covariates; regression model; social determinants. hh_reading_radius.py radius 2.332, 10 phrases, 1 of 6 paragraphs covers 8 of 10 (p.18, the scale-up paragraph).
Quotes.
Q1 (p.14): "'street science' does not devalue science, but rather re-values forms of knowledge that professional science has excluded and democratizes the inquiry and decision-making processes."
Q2 (p.15): "scientific knowledge is always 'co-produced'; science and politics are interdependent, each drawing from the other in a dynamic iterative process."
Q3 (p.16): "The tendency of social epidemiologists has been to turn the 'social determinants' of health into covariates in a regression model. This quantification of social experience often misses the social contexts."
Q4 (p.18, radius): "one difficulty that local knowledge presents is that its insights are often very contextual, while policymaking tends to make general rules ... Scaling up knowledge from local settings to more general policy is a necessary task."
Q5 (p.19): "The complementary view assumes that citizens have political rather than technical insight, so citizens are asked to offer values while experts retain autonomy over technical issues. This misses ... that technical expertise is 'co-produced'."
What it binds in this project.
C1 Q5 is the test the thesis restructuring must pass: if Harambee House's network supplies only values and the manuscript supplies all the technique, the paper is the complementary model Corburn rejects. The co-production evidence in the record is Kait's question of 2026-10-20 (the port was built around the residents -- does route proximity follow the 1937 grades?), which produced hh_holc_routes.py and the siting box; the thesis must state that lineage where the box stands, so the problem framing is visibly the community's.
C2 Q3 against the project's own method: tab:health and the areal model turn residents into covariates; the manuscript's guard is that every such model waits on the street-level perimeters the residents supply (l.232) -- the perimeters are the contextual knowledge, and the model does not run without them.
C3 Q4 is the limitation section's frame: the hourly foundation, the weekly cycle and the FEM reconciliation are contextual to one corridor with three receptors; the limitation section states what generalises (the method: rules before runs, placebo size, the detectable limit beside every grade) and what does not (any number).
APA acquisition (verified against the excerpt's citations): Jasanoff, S., and Wynne, B. (1998). Science and decisionmaking. In S. Rayner and E. L. Malone (Eds.), Human Choice and Climate Change, Vol. 1 (pp. 1-87). Battelle Press (book chapter). Wynne, B. (1991). Knowledges in context. Science, Technology, and Human Values, 16(1), 111-121 (article).

## HL -- 2026-10-23, CEAR v1.0.34 turn 14 (native). Corburn, J. (2005). Street Science: Community Knowledge and Environmental Health Justice. MIT Press. Book; Introduction, pp. 14-19 (part1 of the split text, connector-truncated; the excerpt file corburn2005_streetscience_intro_excerpt.txt holds the Introduction's argument paragraphs; the full-text run is in the cmd block). Prior pass: lit86a batch only; cited in the manuscript as corburn2005.
hh_reading_graph.py tag cor86a, seeds co-produced; local knowledge; deficit model; scale up; place; 15 given terms, klocal 30 -> 45 nodes, 70 PMI edges; lift deficit model 9.5, scale up 9.5, co-produced 5.8, local knowledge 2.4, place 2.1; clique kept under protection: covariates; regression model; social determinants. hh_reading_radius.py radius 2.332, 10 phrases, 1 of 6 paragraphs covers 8 of 10 (p.18, the scale-up paragraph).
Quotes.
Q1 (p.14): "'street science' does not devalue science, but rather re-values forms of knowledge that professional science has excluded and democratizes the inquiry and decision-making processes."
Q2 (p.15): "scientific knowledge is always 'co-produced'; science and politics are interdependent, each drawing from the other in a dynamic iterative process."
Q3 (p.16): "The tendency of social epidemiologists has been to turn the 'social determinants' of health into covariates in a regression model. This quantification of social experience often misses the social contexts."
Q4 (p.18, radius): "one difficulty that local knowledge presents is that its insights are often very contextual, while policymaking tends to make general rules ... Scaling up knowledge from local settings to more general policy is a necessary task."
Q5 (p.19): "The complementary view assumes that citizens have political rather than technical insight, so citizens are asked to offer values while experts retain autonomy over technical issues. This misses ... that technical expertise is 'co-produced'."
What it binds in this project.
C1 Q5 is the test the thesis restructuring must pass: if Harambee House's network supplies only values and the manuscript supplies all the technique, the paper is the complementary model Corburn rejects. The co-production evidence in the record is Kait's question of 2026-10-20 (the port was built around the residents -- does route proximity follow the 1937 grades?), which produced hh_holc_routes.py and the siting box; the thesis must state that lineage where the box stands, so the problem framing is visibly the community's.
C2 Q3 against the project's own method: tab:health and the areal model turn residents into covariates; the manuscript's guard is that every such model waits on the street-level perimeters the residents supply (l.232) -- the perimeters are the contextual knowledge, and the model does not run without them.
C3 Q4 is the limitation section's frame: the hourly foundation, the weekly cycle and the FEM reconciliation are contextual to one corridor with three receptors; the limitation section states what generalises (the method: rules before runs, placebo size, the detectable limit beside every grade) and what does not (any number).
APA acquisition (verified against the excerpt's citations): Jasanoff, S., and Wynne, B. (1998). Science and decisionmaking. In S. Rayner and E. L. Malone (Eds.), Human Choice and Climate Change, Vol. 1 (pp. 1-87). Battelle Press (book chapter). Wynne, B. (1991). Knowledges in context. Science, Technology, and Human Values, 16(1), 111-121 (article).

## HM35 — Joint posterior contrasts and the E6 identity

Status: new addendum; not yet appended to the repository master notes.
Basis: GitHub main observed at 6dc23b38926c7d21e4ca30e84343b1a26a869414.

Rubin, D. B. (1981). The Bayesian bootstrap. The Annals of Statistics, 9, 130–134. Bibliographic identity corroborated by the Schervish project text. The original five-page OCR was inspected; it is substantially corrupt. The repository's cleaned transcription is a reading aid, not independently verified primary text. Its p.2 multinomial-proportion variance also appears to omit a factor n in the denominator. Do not quote its mathematical transcription as authority.

Native run: attached hh_reading_graph.py and hh_reading_radius.py on an explicitly labelled five-page selection of that aid, tag hm35a: 39 nodes; 133 PMI edges; radius 1.977. The initial radius selection covered 6 of 7 target phrases and omitted correlation. Expanding --cover to 1.0 selected 4 of 7 paragraphs and covered all 7. This is not a whole-book or whole-corpus run. Outputs and the exact selection accompany the bundle.

Passages examined: p.2 probability weights attached to observed observations; p.3 the bivariate correlation example; pp.4–5 finite observed support and sensitivity to model assumptions. Short phrases from the labelled aid: “the vector of probabilities to attach to the data values”; “xi is bivariate”; “sensitivity of inference to model assumptions”. These are locator text, not newly verified quotations for the manuscript.

Implementation consequence: a joint observation receives one weight, not independently chosen weights for its coordinates. For the CEAR extension, the observation unit is a calendar block containing the paired receptor and Tybee hours. This extension assumes block exchangeability; Rubin's iid illustration does not verify it for atmospheric time series. The new diagnostic uses common hours, shared weights, and 1-, 2-, 4-week sensitivity; it leaves the old estimates intact.

Corpus tooling: both attached graph and radius scripts exclude .partN.txt even when supplied explicitly. The prior Corburn part1 commands therefore fail in these versions. Use the inventoried whole Corburn text for the full-text run; do not relabel a selected part as a whole book. Seeded lift prioritizes retrieval; it does not establish expert endorsement, truth, or causal importance.

Acquisition: no new paper requested. Already available texts suffice for this repair. Current raw data and current manuscript bytes, not another bibliography, are the execution prerequisites.

## HM38 — Port EJ scope and distinct exposure quantities
Greer, F., Bin Thaneya, A., & Horvath, A. (2024). Environmental justice and systems analysis for air quality planning in the Port of Oakland in California. Environmental Science & Technology, 58, 8135–8148. DOI: 10.1021/acs.est.3c07728. Repository text inspected through p.6; connector truncated thereafter. Native graph and radius used an explicitly labelled selection from pp.3,4,6, not the entire article.
The model requires an emissions inventory before source–receptor mapping, population exposure and health damages. Section 3.3 distinguishes concentration from inhaled mass. Section 3.2 explicitly excludes off-port routes where destination data are missing. This supplies a concrete limitation precedent, not permission to treat excluded sources as zero or to import Oakland estimates into Savannah.
CEAR consequence: define separately the emission-source boundary, receptor domain and population support; neither a traffic count nor a receptor concentration alone establishes inhalation intake or health damages. Keep the existing observational contrasts distinct from any prospective emission-inventory model. Do not transfer this article's monetary estimates or treat its framework as an already fitted Bayesian CEAR model.

## HM41 verified archive and conditional HOLC analysis
Dictionary: open_data/HOLC_2022/README.HOLC.all.txt;2010 CACES predictions and census counts; population weight=total*PHOLC. Archive integrity and actual counts: met/hm41_archive/summary.json. Conditional block/tract Bayesian bootstrap uses4000 shared gamma-weight draws. Results: holc_spatial_reweighting.csv. Spatial dependence beyond tracts and CACES error remain unvalidated; no causal or current dispersion claim.

## HM43 comparator sensitivity and temporal support
2010 CACES grade-fragment inputs; weight=total*PHOLC. All four comparator contrasts use common4000 gamma draws per block or tract. Leave-one-tract-out changes are descriptive influence diagnostics, not new posterior fits. Spatial weights do not propagate CACES model error or establish causation. Temporal support is measured from actual retained files, with unverified AIS day conventions flagged. Outputs: met/hm43_support. No contemporary joint model is claimed.

## HM45 joint weather comparison

Condition minus dry is standardized to fixed empirical condition-stratum proportions; both groups use shared exponential calendar-block weights. Site and Tybee are paired before subtraction.7/14/28-day sensitivity; no parametric likelihood, source share or validated physical verdict. RH flags are used only when sensor-derived PM matches the wide panel. Fog remains a proxy. SO2 not refit. Source reading: Barkjohn2021 repository excerpt pp1-5, true collocation and daily averaging; Rubin1981 cleaned reading aid, assumptions and empirical support, not a verified original transcription. Local compilation and visual QA are separate.

## HM46 — Conditional block weights and calibration provenance
Reading scope: two selected paragraphs from the repository Rubin1981 cleaned reading aid (blob bc97041204354c3bd853fa0410cd6600d70b2197), labelled pp.1 and5. This is not a verified original transcription or new full-paper reading. The original attached hh_reading_graph.py and hh_reading_radius.py ran natively on those paragraphs; their output files accompany the response. The source warns that bootstrap inference remains sensitive to model assumptions. HM46 applies that warning through an explicit cancellation fixture: when each group-cell mean draws all observations from one block, its block weight cancels from numerator and denominator. Fixed stratum proportions then prevent variation in that contribution. The algebraic fixture, not the reading aid, establishes this implementation property. No source-specific atmospheric mechanism is inferred.

## HM47 - Calibration scope and observed-humidity selection
The original attached graph and radius scripts ran natively on selected Barkjohn2021 repository-excerpt paragraphs labelled p.3 and p.4 (blob835c647e9e47fac7cc6848bb7807ad98d1c2d3d8; reading-aid labels, not journal pages). The passages distinguish true collocation from map proximity and daily calibration comparisons from short-term variability. Full-paper reading is not claimed. Method consequence: matching a derived PM value to the wide panel validates that row's computational provenance, not its ambient accuracy. HM47 therefore qualifies observed-RH rows individually, preserves all discrepant imputed values, and treats the resulting time-selected subset as a separate sensitivity. The alternative random-target block model is explicitly distinct from HM45's fixed empirical target; neither obtains physical validity merely from a narrow interval.

## HM48 - Target probabilities and empirical support
The original attached graph and radius scripts ran natively on selected passages labelled p.2 and p.4 of the Rubin1981 cleaned reading aid (blob bc97041204354c3bd853fa0410cd6600d70b2197). This is not a verified original transcription or full-paper review. The passages distinguish uncertain probabilities over observed values from assumptions about unobserved support. Application: fixed condition-stratum proportions and block-reweighted proportions specify different target-distribution models. Neither is established as the universally correct uncertainty model by this exercise. The manuscript amendment explicitly identifies this distinction, retains the previous comparison and presents both intervals together.

## HM49 - Microtypography scope
CTAN's microtype package description (https://ctan.org/pkg/microtype, retrieved2026-10-25) was processed through the original attached graph and radius scripts on two selected description blocks. This was not the user manual, which could not be fetched. The package controls protrusion, font expansion, spacing, kerning and letterspacing. Disabling the whole package to silence one footnote-patch warning would change more typography than the reported warning identifies. No such configuration change is proposed. The exact footnote-patch cause remains unverified. The existing warning is nonfatal in the actual66-page compile; visual review remains necessary.

## HM51 support-preserving reweighting

Source: text_lit/repo/literature/rubin1981_bayesian_bootstrap_cleaned.txt, blob bc97041204354c3bd853fa0410cd6600d70b2197. This is a repository reading aid, not a verified original transcription. The native graph and radius run used selected passages labelled pp.4-5: 29 nodes,57 positive-PMI edges; radius2.206 selected the p.5 paragraph, covering7 phrases. Its opening depended on p.4, which was additionally inspected in full. Page labels belong to the aid. No new whole-paper or whole-corpus claim.

The aid asks whether a model can assume that all possible distinct values have been observed, and discusses smoothing as an additional model assumption. That motivates the implemented singleton-support diagnostic; the counting proof and weighted-mean identity establish its result independently of the transcription. No unidentified source value is generated by positive reweighting. Do not interpret smoothing, coarser strata, or wider intervals as automatic calibration.

No acquisition request: this source and the previously investigated Mathieu-Campbell et al.(2024) humidity study are already in the inventory. The original Rubin transcription remains unverified.

## HM52 community knowledge and identification limits

Corburn introduction repository reading aid, blob 9907348ad3296de1c24a80bd16a1a8ae450bfa18; selected paragraphs labelled pp.15,17-19. Original-page verification was not performed. Native graph and radius:28 nodes,44 PMI edges,radius1.894; adjoining pp.18-19 paragraphs selected,5/5 phrase coverage. This is a bounded revisit, not newly acquired literature. The aid distinguishes community involvement in problem framing from experts assigning communities only a values role, and cautions against unjustified generalization.

Implemented consequence: absent connector-specific identification restricts an empirical claim; it does not require community priorities to await a discontinued data request. Existing policy citations remain. No demonstrated local intervention effect or new acquisition is asserted.

## HM53 credible regions

Robert (2007), The Bayesian Choice, section5.5.1, selected project-file paragraphs12082 and12109. Native graph:14 nodes,3 PMI edges;radius1.661,two paragraphs,5/5 phrases. Sparse excerpt retrieval, not whole-book review. Credible-region construction presupposes a defined posterior; it is not a point-null test or an equivalence criterion. Native two-posterior fixture:both Pr(positive)=0.879 and both intervals include zero,but equivalence mass at epsilon0.1 is1 versus0. Synthetic only. The source motivates the separate equivalence condition; the fixture proves the implementation-independent distinction.

## HM54 style integration: empirical measures

Continues the preceding native style preparation: selected Rubin repository-aid paragraphs pp.1-2, graph15 nodes and8 PMI edges,radius1.930. The probability-weight paragraph and its preceding assumptions paragraph were inspected. This is not an original-transcription verification or new whole-corpus run. The empirical-measure formulation re-expresses the existing paired block functional; it does not introduce a Dirichlet-process estimator. The preparation fixture matched the two formulations across1000 draws and7 strata to1.78e-15.

## HM57 joint HOLC ordering and export audit

Lane et al. (2022), DOI10.1021/acs.estlett.1c01012:2010 model-predicted pollution, population weighting, within-city and within-grade distinctions. Zhou, X., Yang, S., and Reich, B. J. (2025), Estimating the Causal Effect of Redlining on Present-day Air Pollution, arXiv:2501.16958v2, DOI10.48550/arXiv.2501.16958, preprint. Sections3-7 inspected; a short normalized-symbol assumptions excerpt was processed natively with hh_reading_graph and hh_reading_radius:10 nodes,2 PMI edges,radius1.758,5 paragraphs covering6 phrases. Sparse retrieval, not exhaustive literature coverage.

Implemented consequence: evaluate the joint ordering claim directly instead of substituting D-A for a monotone gradient. A causal extension must defend proxy timing, interference restrictions, latent-model identification and multi-chain diagnostics. It is not the model fitted here. No user acquisition is required for the accessible preprint.

## HM58 transport reading and reference semantics

Native preparation used selected extraction-page10-13 prose from Venkatram and Schulte(2018),Urban Transportation and Air Pollution,repository text blob9f29e5671bbb93f3348133fd84c90a2c7735446b. Graph36 nodes,118 PMI edges;initial radius1.747,expanded3.493. Phrase coverage still omitted the page11 scale-and-steadiness premises,which were inspected explicitly. Extraction labels are not printed book pagination. The full-book local graph is a separate retrieval product,not a claim of exhaustive manual reading.

Implemented consequence:separate emissions from counts and receptor concentrations;verify what a reference-subtracted variable contains before subtracting another reference. The native fixtures distinguish persistent level differences,weekly differences,and double-reference cancellation. No unverified numerical validity radius is taken from the damaged OCR comparison sign.

## HM59 calibration evidence and fixed support

Barkjohn,Gantt,and Clements(2021),doi10.5194/amt-14-4617-2021. Repository aid blob835c647e9e47fac7cc6848bb7807ad98d1c2d3d8 and primary article sections2.1,2.2,3.2 consulted. Native graph on selected extraction pages3-4:23 nodes,31 PMI edges;radius1.868 selected the collocation paragraph,5/5 phrase coverage. The daily-averaging paragraph was inspected separately because phrase coverage omitted that premise. Whole-aid local retrieval is additional evidence,not a whole-paper reading claim.

The study distinguishes true collocation from apparent proximity and validates principal comparisons at24-hour resolution. A distant Tybee comparison is an exposure comparison,not an instrumental collocation. Implemented consequence:hold observation support fixed across block lengths,compare receptors directly,and quantify constant differential-offset sensitivity without borrowing the national RMSE as a Savannah bias prior. No new acquisition required.

## HM60 calendar weighting and manuscript milestone

Barkjohn et al.(2021),DOI10.5194/amt-14-4617-2021,subsection Subsetting the Iowa dataset in repository full-text blobc67f38d7113c569f5ab838ce16b47b44d249dcc1. Selected extraction-page3 paragraphs processed natively:10 graph nodes,3 PMI edges,radius1.820,three paragraphs covering4 phrases. Their deliberate rebalancing and comparison of meteorological distributions motivate examining our observation weights. Equal-year-month standardization below is our sensitivity specification,not a method attributed to that paper. No national RMSE is used as a local calibration prior.

## HM62 reviewed preliminary-report milestone

HM60 PDF hashdf65efb1eb2f603ec86fa7d45cdb470e3e94d5fcb276df60716ba1041e05f776;source hash78a2db20b5ac17aaf3e07a0162bc70ef06f5233e1763a815b91b2848aebe713d. All68 pages rendered;no text-empty pages,no detected outside-media text rectangles,no outer-edge ink.1517 named links resolved;all16 table rows match source;section8.4.7 is on page58,tables63-64 on59. Scope:rendering and programmatic geometry plus focused text and numeric review;not an exhaustive human typographic or scientific certification. Keep the unused-footnote microtype warning documented. Replace preceding table with an explicit Table63 reference at next source revision. Native reading graph on rendered pages58-59:27 nodes,88 PMI edges,radius1.671;one of22 paragraphs covers four phrases,so full focused pages were inspected beyond the selected paragraph. No new model or external literature claim. Local publication is byte-verified;cloud synchronization is checked separately.

## HM63 redlining and delayed-transport review

Read Lane et al.(2022),DOI10.1021/acs.estlett.1c01012,methods and results;Batterman,Ganguly,and Harbin(2015),DOI10.3390/ijerph120403646,emissions,steady-state dispersion and limitations;Batterman,Cook,and Justin(2015),DOI10.1016/j.atmosenv.2015.02.047,traffic temporal factors. Native graph of selected excerpts was weak:Lane6 nodes and0 edges;Batterman5 nodes and5 edges,with dispersion lost in clique filtering. Explicit methods reading,not nominal phrase coverage,determined the protocol. Do not reacquire existing Lane data. Zhou,Yang,and Reich(2025),arXiv2501.16958:abstract and metadata only;full methods pending.

## HM66 primary history and check-in citation update

Received Martha L.Keber,Low Land and the High Road,City of Savannah Department of Cultural Affairs,2008. Uploaded PDF SHA25613d1f580843bf401f2d70732153f06a88803bd384b0b93d0a45bcb81133d93cb. Publication date corrected from earlier2006 research-project lead. Read title/credits,introduction,selected housing/community passages and final map;scanned extracted text for redlining/HOLC terminology. OCR has duplicated/noisy layers:use PDF page locators and do not treat failed keyword search as exhaustive absence. Printed p.34 identifies Sanborn D as dwelling;printed p.138 credits SAGIS February2008. Native graph on six selected page excerpts:16 nodes,19 PMI edges,radius2.419;selector covered phrases in2/7 paragraphs,so remaining selected source passages were read directly. Not a claim of exhaustive148-page reading or map georeferencing.

Verified Noelke et al.2022 DOI10.1371/journal.pone.0267606,Mujahid et al.2022 DOI10.1073/pnas.2201140119,and Batterman,Cook,and Justin2015 DOI10.1016/j.atmosenv.2015.02.047 against full public source text. Added alongside Keber at their actual points of use. Existing130 bibliography entries retained;new count134. Garcia and Zhou exploratory/course-origin methods not promoted into fitted CEAR claims. No full book or photographs added to the public repository.

## HM67 four-source native PDF intake

Processed the supplied Keber2008(148pages),Batterman/Cook/Justin2015(32pages),Mujahid et al.2022(1page),and Noelke et al.2022(23pages) PDFs. All204 pages extracted and rendered. Actual source hashes and page-level diagnostics are in text_lit/qa/HM67/manifest.json and page_quality.csv. Keber reading view suppresses duplicate GlyphLessFont OCR on125pages;all raw extraction retained. Noelke has202 unmapped math-font glyphs;Batterman displayed equations need source-PDF consultation. Full-document VQA and table-to-data transcription are NOT certified. No fresh OCR engine was run.

Native graph/radius runtime functions were recovered from source blobs3abbb86e5686f40af465ea46779cd5137f4479bd and d790e30c1a22968a7d16c5792cfdd4dc1df0ba00. Notebook adapters omit help/docstrings,selftests and CLI entrypoints,not the analysis functions. Keber85nodes/1177edges;Batterman84/1090;Mujahid42/81;Noelke68/927. All3275 positive-PMI edges exported. Whole-text graph computation is not a claim of exhaustive human reading. Selected methods passages read beyond abstract where needed.

## HM69 traffic bins and community scope

Batterman,Cook,and Justin(2015),DOI10.1016/j.atmosenv.2015.02.047,author-manuscript pp.4-6 read beyond the graph selector. Their commercial class4-13 aggregate includes buses and is not interchangeable with our legacy heavy class8-13 or9-13 sensitivities. Their descriptive same-weekday normalization uses preceding AND subsequent weeks;do not reuse that baseline across a forward-validation boundary. REAL Task Force(2021),printed57/PDF29,read:Dr.Mildred McClain is EJ convener and approach designer;retain co-founder in our project attribution. HH/CFEJ constituency is broader than sampled communities. No new health claim is inferred.

## HM70 validation and source scope

Batterman,Cook,and Justin(2015),Temporal variation of traffic on highways and the development of accurate temporal allocation factors for air pollution analyses,DOI10.1016/j.atmosenv.2015.02.047,pp11-13 read beyond HM69 radius. The authors separate best-case site-specific performance from the independent I-96 evaluation. National profiles can have high correlation yet substantial relative bias;vehicle class and weekday/Saturday/Sunday/holiday distinctions matter. FHWA axle-size classes do not identify fuel or emissions. Do not import Detroit coefficients or passenger-car-equivalent factors into Savannah. Implemented here: prohibit emission claims and separate predictor construction audit from held-out validation and pollution inference.

## HM71 policy and community evidence

Read REAL2021 printed57-60:McClain is EJ committee convener and approach designer;recommendations are committee positions,not private instructions or endorsement. Read Keber2008 printed37,45-46,121-122:paving,drainage interventions,protective rezoning and resident participation;no current service shortage inferred. Read Noelke et al2022,DOI10.1371/journal.pone.0267606,especially pp2-8,19:geographical support and classification are not causal identification. Correct the misleading2021 filename in citations,not by renaming source files. Native hash-verified graph runtime53d8e708248252890b7e5feea364a5c6a5b07889 ran on REAL EJ excerpt and full Noelke text;44nodes214edges and41nodes420edges respectively. Inverse-PMI radius page selection retained whole pages rather than greedy paragraph selection.

## HM72 bibliographic identity and HOLC proxy reading

Read text_lit/extracts/HM67/mujahid2022holc.txt,blob75aae374599503faa9a78acf78805f61e443baed,and raw extraction858a14d437cd4aa2f725465dae09f179fc2ac8c6. HOLC maps proxy a broader discriminatory system;discriminatory lending predates the maps. Read REAL PDF cover,purpose and introduction:group author Racial Equity and Leadership Task Force;cover title Georgia Systemic Change Alliance Savannah Report;submitted to Mayor and City Council. Sapelo is funder and report recipient;PSE provides technical assistance. Do not invent a dual-edition distinction or infer publisher from recipient. Year2021 is supported;September creation metadata is not treated as a publication date. User-supplied URL retained as locator;live URL availability not independently checked. Merge duplicate Noelke and Keber entries introduced by HM71;preserve pinpoint citations.

## HM73 inference scope and operational proxies

Examined text_lit/repo/literature/2004 How much should we trust differences-in-differences estimates.txt,extracted pp1-10 returned by the connector,especially pp1,3,8,10;serially dependent data can invalidate nominal intervals even with normal innovations. Examined giuliano2007_ab2650_excerpt.txt,pp1-8 as staged;appointments and regulation did not automatically reduce measured queues or transaction times. These sources limit the inferential and policy claims,not merely decorate the bibliography. Examined the authors HonestDiD README blob6f3f883bb93bf5daff3b7dfcb70554a6e69ba938:relative-magnitudes inference requires event-study coefficients and their joint covariance and accounts for estimated pre-trends. The manuscript scalar maximum and widened normal band are not that implementation.

## HM74 covariance conditions and coverage experiment

Examined staged Driscoll-Kraay1998 text,blob89a4b5a5433ab686efd86f7237a2758a41e2a865,returned pp1-6:large-time asymptotics,mixing and moment conditions,covariance stationarity for estimator normality. This does not validate a finite-sample interval by citation alone. Revisited HM73 Bertrand-Duflo-Mullainathan radius selection,especially extracted p17:their state-block bootstrap preserves whole state time series and refits the model;it is not evidence that one-day blocks suffice in CEAR. Li et al2023,chapter4,pp174-179 distinguishes the regression error law and coefficient covariance.

## HM75 covariance-method identity

Examined met/hm74_calibration/graph/1998_Consistent_Covariance_Matrix_Estimation_with_Spatially___HM74_radius_v1.md,blob a1c09f593893a4dfd38501ba8a108f4500b9cdc4,especially extracted p13:the normality argument requires mixing,moments and asymptotic covariance stationarity. The paper defines a time-series HAC covariance construction on cross-sectional average moments. HM74 instead uses disjoint calendar-group CR1;three-day grouping is not DK3. Neither successful compilation nor the oracle benchmark validates the untested HAC implementation.

## HM76 temporal methods and spatial support

Verified sb_var in hh_network_shift.py:geometric circular blocks with mean3weeks feed scalar sampling variances to Bayesian pooling. This is not the same algorithm as Dirichlet fixed-week regression in hh_l1_bb.py,and neither was tested by HM74. The hierarchy takes scalar SEs rather than a full cross-station covariance. Examined text_lit/repo/literature/lane2022_redlining_excerpt_b.txt,pp345-348:historical grades,within-grade disparities and population-weighted intraurban comparisons do not define physical diffusion coefficients. Existing municipal GeoJSON is staged;old waiting-for-boundaries language cannot be inferred from the comparison code comments.

## HM77 geographical support without outcome selection

Examined text_lit/extracts/HM67/noelke2022.txt,particularly pp2-8. Historical grades and present tracts overlap rather than nest;classification rules and unrated portions change the question. The published construction excludes water. HM77 instead compares the full staged municipal footprint with the legacy HH circle proxy and explicitly reports no water mask. Do not call either definition the true HH constituency or report area differences as exposure errors.

## HM78 area support and recorded satellite evidence

Examined HM77 noelke2022 radius output,especially extraction pp4 and6:overlap fractions,mixed classifications,unrated areas and exclusion of water change interpretation. Read bwpw_field_stdout.txt and met/between_within_pw_no2field_v1.csv:6HHcells,1AB,1D,1E,388NG;field summaries have no weekday signature. All12contrasts are TOO-THIN and SPATIAL;population weights fell back to equal weights. Do not conflate this archived field run with the distinct2010grade-fragment analysis or every other TEMPO model.

## HM79 existing collection paths and physical integration

Examined ga511_poll.py:511GA event/messagesign endpoints,point coordinates,reported/polled timestamps and message-derived travel times. They are not municipal polygons or historical truck trajectories. Examined ksav_pull.py:IEM GA_ASOS SAV METAR/ASOS observations,year caches and UTC processing;do not substitute a new meteorological period for the study record. Both collectors have obsolete home-directory defaults,so this run consumes only pinned canonical inputs rather than invoking those defaults. SAGIS supplies existing municipal boundaries. Examined route-line and point-kernel implementations. Attempts to retrieve two physical text_lit files returned binary responses,not readable text;no new full-text reading of them is claimed. The staged Noelke reading pipeline is repeated locally for observation-support interpretation.

## HM80 reanalysis rather than repeated status edits

Examined hh_diurnal_align.py to verify hourly heavy construction and DST handling;its traffic is daily classified volume allocated by all-vehicle hourly fractions. Examined hh_l1_bb.py and stored NO2 results;Bayesian block regressions and Gaussian space-time models are separate methods with separate validation. Read staged rubin1981_bayesian_bootstrap_cleaned.txt,explicitly a transcription aid:observed-support and model assumptions remain substantive. This implementation uses a defined penalized projection functional and shared calendar-block weights,not a stationary-bootstrap label or an IID-normal confidence interval.

## FEM paired reconciliation v2
Examined the legacy FEM producer,hh_aqs_fem_check.py,the reduced AQS schema,hh_screen_parity.py,and the two competing figure generators. The original producer used ordinary independent day resampling and did not select POC explicitly. The replacement follows the Rubin1981Bayesian-bootstrap definition already cited in the manuscript,with explicit observed-block support and exchangeability assumptions. Lahiri2003supplies the dependence context;four/seven-day sensitivity is not itself a calibration proof. The staged Rubin transcription is a retrieval aid,not a newly verified primary scan. Existing figure labels,return links,and table identity are retained;the old interval-cross judgment is not imported into the paired posterior.

## Joint v3 repair: dynamic literature expansion
Added an authored review of the Stan User Guide GP,efficiency and time-series chapters and connected it to the preceding reparameterization,SBC and cross-validation review. Source URLs,Git blob identifiers,examined sections and primary-text follow-up targets are recorded in literature/joint_repair_literature_review.txt. These are reviewed documentation passages and an authored synthesis,not a claim to have examined all underlying papers. Implemented consequences:paired latent scales/covariance/coefficient draws,conditional Gaussian algebra,posterior predictive mixtures,training-only preprocessing,development-only blocked assessment,and documented next candidates for persistent episodes. No time-varying volatility model is claimed fitted.

## Sampler-only pilot ESIS v1

Examined the Turing elliptical-slice implementation overview and its Murray,Adams and MacKay2010reference,and the prior/MCMC sections of Kastner's updated stochvol article/vignette. Scope and primary-text limits are explicit in literature/sampler_pilot_review.txt. This motivates a sampler-only experiment,not a financial observation law for pollution.

## V1038T03 — metric and cover sensitivity

Chazal, F., & Michel, B. (2021). An introduction to topological data analysis: Fundamental and practical aspects for data scientists. Frontiers in Artificial Intelligence, 4, 667963. https://doi.org/10.3389/frai.2021.667963

Reviewed the public pipeline, metric, Rips, Mapper and homology sections. The153word excerpt uses section-block markers,not PDF pages. Native PageRank core recomputation gave49nodes and8positive-PMI edges;not a full CLI or expert-ranking claim. Local finish runs both repository reading CLIs with twin merging explicitly disabled to avoid the known seed-loss branch. Implemented consequences: scaling and elapsed-time sensitivity,matched geometry alternatives,and reported landmark approximation radii.

## V1038T06 — finite-data stability and Bayesian diagram assumptions

Reviewed Chazal's2012Dagstuhl stability slides and verified Chazal,de Silva,and Oudot(2014),Persistence stability for geometric complexes,Geometriae Dedicata173,193–214,DOI10.1007/s10711-013-9937-z. With Rips edge-distance parameterization,the finite-data bottleneck bound is2times the landmark covering radius. A landmark feature with lifetime greater than4times that radius cannot match the diagonal under that bound;failure is inconclusive,not absence of full-data loops or population topology.

Reviewed Maroulas,Nasrin,and Oballe(2020),SIAM Journal on Mathematics of Data Science2(1),48–74,DOI10.1137/19M1268719,PDF pages9–10. M1separates homological dimensions and Theorem3.1requires independent observed diagrams. Alternative scalings,landmark choices,and overlapping windows are not independent replicate diagrams merely because multiple CSVs exist. The model uses a substitution likelihood on diagrams;its posterior intensity is not a point-cloud likelihood or freight effect. Local graph/radius execution uses the supplied,clearly attributed source blocks;one paragraph is explicitly CEAR mathematical application.

Native source graph used recovered PageRank computations on selected prose;the canonical reading CLIs are executed by the local finish step,not claimed executed natively.

## V1038T07 — response-weighted graph filtration

Reviewed Ballester,Casacuberta,and Escalera(2026),chapter3,PDF pages24–28 and31. The weighted-graph construction requires a vertex to enter no later than its incident edge. T07 specializes this to vertex value z_i=y_i or -y_i and edge value max(z_i,z_j) on an already fixed predictor graph. This is response-threshold H0,not the distance-filtration H1 of T03/T06. The supplied source aid normalizes prose/formulas and preserves PDF locators. Original hh_reading_graph.py and hh_reading_radius.py are executed by the local finish step;native source review and recovered-core graph calculations are distinguished from those CLIs.

No new acquisition request. Existing Bayesian persistence and tensor references remain in the source inventory;no posterior is inferred by calling descriptive graph output Bayesian.

## V1038T08 — summaries versus correspondence

Reviewed Dryden and Mardia(2016),section12.1.1,printed269/PDF297:global comparison does not locate the differences. Reviewed Ballester,Casacuberta,and Escalera(2026),section6.2.6 on comparing representations over the same point set. Implemented consequence: preserve dates as vertex identities and compare coassignment matrices,not arbitrary component labels or component counts alone. T08 is not an implementation of representation topology divergence,thin-plate-spline deformation,or a Bayesian shape model. Source-aid typography is normalized and mathematical prose partly paraphrased;not certified verbatim formulas. The local finish runs the canonical graph/radius CLIs;native source review and recovered-core calculations are separately identified.

## REDO_R02 — canonical seeded graph and radius execution

Both repository CLIs were blob-verified and executed in order on two full PDF extractions. Both built-in selftests passed. No substitute graph implementation was used. Candidate-strip rules remove PDF control-token noise;source formulas remain. Twin merging is explicitly disabled to avoid the known seed-loss branch. PDF and script hashes,arguments and return codes are in the reading receipt. The prior T09R01 review note did not meet the requested fresh-pipeline requirement;this entry supersedes that procedural claim without deleting its history.

### chazal2014_full
Seeds: correspondence;distortion;bottleneck
Selected output SHA256: 3714155b1612310a2dde953d35c3d5a738ef1abf6363d837d510be14fa9c751f

# chazal2014_full.txt -- radius 1.807 (edge length 1/PMI), seeds ['correspondence', 'distortion', 'bottleneck'], 7 phrases in radius, 6 paragraphs of 121 (R4b), coverage 7/7

## p.4 para 2 -- hits: bottleneck; distance

This regularity condition ensures that persistence modules behave well:
Theorem 2.3 [7] If U is a q-tame module then it has a well-defined persistence diagram
dgm(U). If U, V are q-tame persistence modules that are ε-interleaved then there exists an
ε-matching between the multisets dgm(U), dgm(V). Thus, the bottleneck distance between
the diagrams satisfies the bound db(dgm(U), dgm(V)) ≤ε.

## p.6 para 1 -- hits: distortion; correspondence; gromov hausdorff; hausdorff distance; distance

198
Geom Dedicata (2014) 173:193–214
4.2 Applications to filtered complexes on metric spaces
When (X, dX) and (Y, dY ) are metric spaces, the distortion of a correspondence C : X ⇒Y
is defined as follows:
dis(C) = sup{|dX(x, x′) −dY (y, y′)| : (x, y), (x′, y′) ∈C}
The Gromov–Hausdorff distance [3, Theorem 7.3.25] between (X, dX) and (Y, dY ) is then
defined by taking the infimum of the distortions among all the correspondences between X
and Y:
dGH(X, Y) = 1
2 inf{dis(C) : C is a correspondence X ⇒Y}
Although dGH is not necessarily finite, it is a distance on the set of isometry classes of compact
metric spaces: (i) it is zero if and only if the spaces are isometric; (ii) a correspondence and
its transpose have the same distortion, so dGH is symmetric; and (iii) the composite of two
correspondences C, C′ is a correspondence with distortion at most dis(C′) + dis(C), so dGH
satisfies the triangle inequality.

## p.6 para 2 -- hits: distortion; correspondence

The theme of the next few examples is that low-distortion correspondences give rise to
ε-simplicial maps on filtered complexes.
4.2.1 The Vietoris–Rips complex
Let (X, dX) be a metric space. For a ∈R we define a simplicial complex Rips(X, a) on the
vertex set X by the following condition:
[x0, x1, . . . , xk] ∈Rips(X, a) ⇔dX(xi, x j) ≤a for all i, j
For a ≤0, note that Rips(X, a) consists of the vertex set X alone. There is a natural inclusion
Rips(X, a) ⊆Rips(X, b) whenever a ≤b. Thus, the simplicial complexes Rips(X, a)
together with these inclusion maps define a filtered simplicial complex Rips(X) on X, the
Vietoris–Rips complex.

## p.9 para 1 -- hits: correspondence

Geom Dedicata (2014) 173:193–214
201
Proof We regard the complexes as Dow(Λ), Dow(Λ′), where Λ = d|L×W and Λ′ =
d|L′×W. Since ε > dH(L, L′) the sets
C = {(l,l′) : l ∈L, l′ ∈L′ and d(l,l′) < ε},
D = {(w, w) : w ∈W}
are correspondences, and dis(C, D) ≤ε. It follows from Lemma 4.9 that the two persistence
modules are ε-interleaved.
⊓⊔
It is worth pointing out that Corollary 4.10 is well known in the special case L, L′ ⊆W =
Rn. The usual argument is based on the Nerve Lemma, so it relies on the local topological
properties of Euclidean space and does not work in general. The elementary proof here shows
that the dependence on the Nerve Lemma is unnecessary.

## p.9 para 2 -- hits: witness complex

4.2.4 The witness complex
Let L, W be two sets (‘landmarks’ and ‘witnesses’) and let Λ : L ×W →R be any function.
For any finite subset σ ⊆L, and any w ∈W and a ∈R, we say that w is an a-witness for
the simplex σ iff
Λ(l, w) ≤Λ(l′, w) + a
for all l ∈σ and l′ ∈L \ σ.

## p.9 para 3 -- hits: witness complex

Given L, W and Λ, we can then define for any a ∈R a simplicial complex Wit(L, W; a) by
σ ∈Wit(L, W; a) ⇔∀τ ⊆σ, ∃w ∈W such that w is an a-witness for τ.
An a-witness is obviously a b-witness for any b ≥a, so there is a natural inclusion
Wit(L, W; a) ⊆Wit(L, W; b). The simplicial complexes Wit(L, W; a) together with these
inclusion maps define a filtered simplicial complex Wit(L, W) with vertex set L, called the
witness complex filtration.


### maroulas2020_full
Seeds: intensity;independent;likelihood
Selected output SHA256: 3d048f2b4236f2eb86e5a2dce1a1a07d7f832a8469ce9d2561990a1a308f7faa

# maroulas2020_full.txt -- radius 1.713 (edge length 1/PMI), seeds ['intensity', 'independent', 'likelihood'], 10 phrases in radius, 6 paragraphs of 118 (R4b), coverage 10/10

## p.4 para 1 -- hits: intensity; likelihood; model

A BAYESIAN FRAMEWORK FOR PERSISTENT HOMOLOGY
51
Another key contribution of this paper is the derivation of a closed form of the posterior
intensity, which relies on conjugate families of Gaussian mixtures. An advantage of this Gauss-
ian mixture representation is that it allows us to perform Bayesian inference in an efficient
and reliable manner. Indeed, this model can be viewed as an analogue of the ubiquitous ex-
ample in standard Bayesian inference where a Gaussian prior and likelihood yield a Gaussian
posterior. We present a detailed example of our closed form implementation to demonstrate
computational tractability and showcase its applicability by using it to build a Bayes factor
classification algorithm; we test the latter in a classification problem for materials science
data.

## p.4 para 2 -- hits: theorem

The contributions of this work are
1. Theorem 3.1, which provides the generalized Bayesian framework for computing the
posterior distribution of persistence diagrams;
2. Proposition 3.2, which yields a conjugate family of priors based on a Gaussian mixture
for the proposed Bayesian framework; and
3. a classification scheme using Bayes factors considering the posteriors of persistence
diagrams and its application to a materials science problem.

## p.4 para 3 -- hits: model

This paper is organized as follows.
Section 2 provides a brief overview of persistence
diagrams and general point processes. Our methods are presented in section 3. In particular,
subsection 3.1 establishes the Bayesian framework for persistence diagrams, while subsection
3.2 contains the derivation of a closed form for a posterior distribution based on a Gaussian
mixture model. A classification algorithm with Bayes factors is discussed in section 4. To
assess the capability of our algorithm, we investigate its performance on materials data in
subsection 4.1. Finally, we end with discussions and conclusions in section 5.

## p.9 para 2 -- hits: intensity; model; prior intensity; poisson; theorem; function

According to Bayes' theorem, posterior density is proportional to the product of a likeli-
hood function and a prior. To adopt the Bayesian framework to PDs, we need to define two
models. In particular, our Bayesian framework views a random PD as a Poisson PP equipped
with a prior intensity while observed PDs \scrD Y are considered to be marks from a marked
Poisson PP. This enables modification of the prior intensity by incorporating observed PDs,
yielding a posterior intensity based on data. Some parallels between our Bayesian framework
and that for RVs are illustrated in Table 1.

## p.9 para 3 -- hits: independent; intensity; likelihood; intensity function; stochastic kernel; model; prior intensity; poisson; function

Table 1
The parallels between the Bayesian framework for RVs and its counterpart for random PDs.
Bayesian framework for RVs
Bayesian framework for random PDs
Prior
modeled by a prior density f
modeled by a Poisson PP with prior intensity \lambda 
Likelihood
depends on observed data
stochastic kernel that depends on observed PDs
Posterior
compute the posterior density
a Poisson PP with posterior intensity
Let (\scrD k
X, \scrD k
Y ) \in \BbbW \times \BbbW be a finite PP, and consider the following:
(M1) For k1 \not = k2, (\scrD k1
X , \scrD k1
Y ) and (\scrD k2
X , \scrD k2
Y ) are independent.
(M2) For k fixed, \scrD k
X = \scrD k
XO \cup \scrD k
XV , and some \alpha : \BbbW \rightarrow [0, 1], \scrD k
XO and \scrD k
XV are inde-
pendent Poisson PPs having intensity functions \alpha (x)\lambda \scrD k
X(x) and (1 - \alpha (x)) \lambda \scrD k
X(x),
respectively.
(M3) For k fixed, \scrD k
Y = \scrD k
YO \cup \scrD k
YS, where the following hold:
(i) (\scrD k
XO, \scrD k
YO) is a marked Poisson PP with a stochastic kernel density \ell (y| x).
(ii) \scrD k
YO and \scrD k
YS are independent finite Poisson PPs where \scrD k
YS has intensity
function \lambda \scrD k
YS .

## p.9 para 4 -- hits: independent; intensity; model; prior intensity; poisson

Hereafter we abuse notation by writing \scrD X for \scrD k
X. The modeling assumption (M1) allows
us to develop results independently for each homological dimension k and then combine them
using independence. In (M2), the random PD \scrD X is modeled as a Poisson PP with prior
intensity \lambda \scrD X. There are two cases we may encounter for any point x from the prior intensity
due to the nature of PDs.


Method consequence: the selected Chazal distortion definition motivates an identity-correspondence bound on full data. The selected Maroulas model requires explicit prior/likelihood and independence assumptions;alternative configurations are not independent data. No posterior fit is claimed. Full-text extraction is not exhaustive human reading.

## R03_PREDICT — topology diagnostics to evaluated response models

Ballester,Casacuberta,and Escalera(2026),Topological Data Analysis for Neural Networks. Full-book and focused-section runs execute canonical hh_reading_graph.py then hh_reading_radius.py with unchanged blob hashes. The full pass selected some catalogue fragments;the focused pages17,18,36–39,92–93 separate prediction loss,training/test distinctions and limitations. Source extraction is not exhaustive comprehension. Selected passages follow with PDF-page locators.

# ballester2026_prediction_checks.txt -- radius 1.524 (edge length 1/PMI), seeds ['prediction', 'generalization', 'training', 'test'], 10 phrases in radius, 7 paragraphs of 52 (R4b), coverage 10/10

## p.17 para 2 -- hits: prediction; prediction tasks

These three kinds of tasks are central in this book.
2.1  Computational Tasks
Classification and regression are particular examples of prediction tasks. In
prediction tasks, datasets can be formally viewed as subsets of the Cartesian
product of two measure spaces X and Y, where elements of Y are considered
labels of elements in X. Such data are distributed according to a distribution
P(X,Y) with marginals PX and PY for the restrictions to X and Y, respectively.

## p.17 para 3 -- hits: prediction; prediction tasks

In prediction tasks, one looks for a measurable function f:X→Y that, given a
value x∈X, outputs a label prediction y∈Y according to some quality criterion.
To precisely define the concept of quality, a loss function
L:M(X,Y)×X×Y→R
is typically employed, where M(X,Y) denotes the space of measurable
functions from X to Y. A loss function indicates the degree of inaccuracy in
predictions relative to a data point (x,y)∈X×Y sampled from the data
distribution —where a lower value signifies greater quality.

## p.36 para 2 -- hits: training

As mentioned in the Introduction, TDA has been used to analyze various
aspects of neural networks, which we have categorized into the following four
groups:
1. Architecture;
2. Input and output spaces;
3. Internal representations and activations;
4. Training dynamics and loss functions.

## p.36 para 3 -- hits: prediction; prediction accuracy; accuracy

This second part of the book includes a chapter dedicated to each of these
four categories. Furthermore, the current chapter describes seven challenges
in which TDA has been applied within these categories:
1. Regularization;
2. Pruning;
3. Adversarial, out-of-distribution, and shifted examples;
4. Detection of trojaned networks;
5. Model selection;
6. Prediction of accuracy;
7. Quality assessment of generative models.

## p.39 para 2 -- hits: test; generalization; accuracy; empirical

Empirical accuracy on a test dataset Dtest is one of the most used metrics
to assess the generalization and performance of a trained neural network.
However, in certain situations, particularly in data-scarce scenarios, it is
beneficial to have performance measures that do not rely on an additional
dataset. Thus, developing measures computed from properties of neural
networks that can be used to predict the test accuracy serves a dual purpose: it
provides a performance measure independent of an extra dataset and captures
the causes making the model (in)effective.

## p.39 para 3 -- hits: test; generalization; training; training dataset; accuracy; dtrain; empirical

Another similar measure that provides information about the performance
of a network is the (empirical) generalization gap. The empirical generalization
gap is the difference between the accuracy in a test dataset and the accuracy in
the training dataset, i.e.,
Gap^(N)=Acc^Dtest(N)−Acc^Dtrain(N).

## p.39 para 4 -- hits: test; generalization; training; training dataset; accuracy

Arguably, predicting the generalization gap is at least as useful as
predicting the test accuracy of a network, as it can be used to compute the test
accuracy only using the training dataset. An analysis of methods that try to
predict this last measure can be found in Jiang et al. (2021). Also, a large-scale
study of generalization bounds and measures of generalization in deep
learning can be found in Jiang et al. (2020).


Implementation consequence: evaluate candidate means on matched forward dates,not infer usefulness from changed topology. This source does not prescribe the local residual smoother or its parameters;those are declared CEAR development choices. The same test windows were inspected in HM80 and subsequent EDA;they are not untouched validation.


# R04_PARTITION — conditional loss, sampling units, and topology

R03 anchor: 11a7b654521ae6adc0bdb892617066ab59313c9a. Preserve R03 forecasts and all original models. No new fitted model or causal claim is introduced.

## Reading

Chazal, F., & Michel, B. (2021). An introduction to topological data analysis: Fundamental and practical aspects for data scientists. Frontiers in Artificial Intelligence, 4, 667963. Native canonical graph/radius run: 82 nodes, 969 positive-PMI edges, radius 2.074, 18 radius phrases. Bibliographic fragments entered the cover; expanded reading used PDF pages 20–23 rather than treating the cover as sufficient. Support-estimation rates require explicit sampling assumptions; bootstrap validity is specific to the object and assumptions. The survey discusses persistence of regression functions, which is distinct from persistence of predictor point clouds.

Maroulas, V., Nasrin, F., & Oballe, C. (2020). A Bayesian framework for persistent homology. SIAM Journal on Mathematics of Data Science, 2(1), 48–74. Native canonical graph/radius run: 80 nodes, 806 positive-PMI edges, radius 1.276, 10 radius phrases. Expanded PDF pages 9–11: assumptions M1–M3 and Theorem 3.1 specify a Poisson-process intensity model and marked observation kernel; Theorem 3.1 also states independent observed diagrams. This is not a posterior for the pollutant-response regression, and is not implemented by assigning bootstrap weights to squared prediction errors.

## Rule before the partition audit

For each preserved prediction table, define paired daily loss difference as reference squared error minus candidate squared error. Keep the same observed dates for both losses. Compare seven fixed k=12 contrasts at block lengths 14 and 28 days. Retain the R03 fold-split construction beside calendar blocks anchored on 1970-01-05 without a fold-label component. Missing dates are never compressed into adjacency.

For each partition, draw 6000 independent Exp(1) weights on the observed blocks and use the same weights for every contrast. The loss functional is sum(weight times block loss sum) divided by sum(weight times block observation count). Normalized block weights have a Dirichlet(1,...,1) distribution; the reported quantity is an observation-count-weighted block-loss functional, conditional on fixed predictions and observed support. It is not a parameter posterior or posterior predictive distribution for new outcomes. Exchangeability of the chosen blocks is an assumption, not established by their count. No verdict is issued for fewer than 30 blocks; that threshold is an inherited workflow safeguard, not a theorem establishing sufficiency. Dependence and reuse of development windows remain obstacles even above the threshold.

Check: point losses must be invariant to partition; calendar results must be invariant to fold relabeling; identical predictions must yield zero paired losses. Action on invalid dates, duplicate days, nonfinite predictions, mismatched manifests, or note collisions: stop without replacing R03. Report cross-specification common dates and equality of stored responses; do not pool specification counts as independent sample sizes.

## Native scope and findings

Parsed the supplied R03 console output: 120 primary rows across 24 cases, displayed to six decimals. Weather-local beats the background model in 24 cases. Sensor-local beats weather-local in 16; centroid-local does so in 16. Both original sensor and centroid linear models beat all three local candidates in four cases: road 510129, PM2.5, HH and WV, F8 and F9. These are descriptive dependent-specification counts, not binomial trials or a model selection rule.

Three available daily tables were reconstructed natively, matching the printed primary RMSEs; both available legacy NO2 prediction tables were reproduced within 1e-12. The 28-day calendar partition has seven blocks for each NO2 table versus nine fold-split blocks, and four for the PM2.5 table versus five. Point losses are unchanged. No 24-table native refit is claimed. The local R04 entry point audits all 24 archived R03 prediction tables, reruns canonical Maroulas reading from the verified R02 source inventory, and appends these notes. Native Chazal reading artifacts remain in the delivered research bundle.


# maroulas2020_R04.txt -- radius 1.276 (edge length 1/PMI), seeds ['posterior', 'intensity', 'likelihood', 'poisson'], 10 phrases in radius, 5 paragraphs of 128 (R4b), coverage 10/10

## p.7 para 1 -- hits: poisson; intensity; marked poisson; stochastic kernel; intensity measure

54
V. MAROULAS, F. NASRIN, AND C. OBALLE
Theorem 2.10 (the superposition theorem).
Let \{ \Pi n\} n\in \BbbN be a collection of independent
Poisson PPs each having intensity measure \Lambda n. Then their superposition \Pi given by \Pi :=
\bigcup 
n\in \BbbN \Pi n is a Poisson PP with intensity measure \Lambda = \sum 
n\in \BbbN \Lambda n.
Theorem 2.11 (the mapping theorem). Let \Pi be a Poisson PP on \BbbX with \sigma -finite intensity
measure \Lambda , and let (\BbbT , \scrT ) be a measurable space. Suppose f : \BbbX \rightarrow \BbbT is a measurable function.
Write \Lambda \ast for the induced measure on T given by \Lambda \ast (B) := \Lambda (f - 1(B)) for all B \in \scrT . If \Lambda \ast 
has no atoms, then f \circ \Pi is a Poisson PP on T with intensity measure \Lambda \ast .
Theorem 2.12 (the marking theorem).
The marked Poisson PP in Definition 2.9 has the
intensity measure given by \Lambda M(C) =
\int \int 
C \Lambda (dx)\ell (x, dm) for all C \in \scrX \times \scrM , where \Lambda is the
intensity measure for the Poisson PP that \Pi M induces on \BbbX , and \ell is a stochastic kernel.
The final tool we need is the probability generating functional, as it enables us to recover
intensity measures using a notion of differentiation. The probability generating functional can
be interpreted as the PP analogue of the probability generating function.
Definition 2.13. Let \scrP be a finite PP on a Polish space \BbbX . Denote by \scrB (\BbbC ) the set of all
functions h : \BbbX \rightarrow \BbbC with | | h| | \infty < 1. The probability generating functional of \scrP denoted by
G : \scrB (\BbbC ) \rightarrow \BbbR is given by
(2.2)
G(h) = J0 +
\infty 
\sum 
n=1
1
n!
\int 
\BbbX n
\left(

## p.7 para 2 -- hits: intensity; poisson; intensity measure

n
\prod 
j=1
h(xj)
\right) 
 \BbbJ n(dx1 . . . dxn).
Definition 2.14. Let G be the probability generating functional given in (2.2). The func-
tional derivative of G in the direction of \eta \in \scrB (C) evaluated at h, when it exists, is given by
G\prime (h; \eta ) = lim\epsilon \rightarrow 0
G(h+\epsilon \eta ) - G(h)
\epsilon 
.
It can be shown that the functional derivative satisfies the familiar product rule [33];
namely, for G = \prod m
i=1 Gi,
(2.3)
G\prime (h; \gamma ) =
m
\sum 
i=1
G\prime 
i(h; \gamma )
\prod 
j\not =1
Gj(h).
As proved in [44], the intensity measure \Lambda of the Poisson PP in Definition 2.7 can be obtained
by differentiating G, i.e.,
(2.4)
\Lambda (A) = G\prime (1; 1A),
where 1A is the indicator function for any A \in \scrX . Generally speaking, one obtains the intensity
measure for a general PP through \Lambda (A) = limh\rightarrow 1 G\prime (h; 1A), but the preceding identity suffices
for our purposes since we only consider PPs for which (2.2) is defined for all bounded h.
Corollary 2.15. The intensity function for the PP whose Janossy densities are listed in
(2.1) is \sum m
i=1 p(x| yi) if m > 0 and 0 otherwise.
Proof. We substitute the Janossy measures \BbbJ n for the PP (see (2.1)) into (2.2). This yields
G(h) =
\int 
\BbbX m
1
m!
\sum 
\pi \in \scrS n
\prod n
i=1 p(xi| y\pi (i)) dxi if m > 0, and G(h) = 1\emptyset otherwise. It is easy to
Downloaded 10/30/26 to 188.92.139.72 . Redistribution subject to SIAM license or copyright; see https://epubs.siam.org/terms-privacy

## p.9 para 2 -- hits: posterior; poisson; intensity; marked poisson; prior intensity; posterior intensity; observed

According to Bayes' theorem, posterior density is proportional to the product of a likeli-
hood function and a prior. To adopt the Bayesian framework to PDs, we need to define two
models. In particular, our Bayesian framework views a random PD as a Poisson PP equipped
with a prior intensity while observed PDs \scrD Y are considered to be marks from a marked
Poisson PP. This enables modification of the prior intensity by incorporating observed PDs,
yielding a posterior intensity based on data. Some parallels between our Bayesian framework
and that for RVs are illustrated in Table 1.

## p.9 para 3 -- hits: posterior; poisson; intensity; likelihood; marked poisson; stochastic kernel; prior intensity; posterior intensity; observed

Table 1
The parallels between the Bayesian framework for RVs and its counterpart for random PDs.
Bayesian framework for RVs
Bayesian framework for random PDs
Prior
modeled by a prior density f
modeled by a Poisson PP with prior intensity \lambda 
Likelihood
depends on observed data
stochastic kernel that depends on observed PDs
Posterior
compute the posterior density
a Poisson PP with posterior intensity
Let (\scrD k
X, \scrD k
Y ) \in \BbbW \times \BbbW be a finite PP, and consider the following:
(M1) For k1 \not = k2, (\scrD k1
X , \scrD k1
Y ) and (\scrD k2
X , \scrD k2
Y ) are independent.
(M2) For k fixed, \scrD k
X = \scrD k
XO \cup \scrD k
XV , and some \alpha : \BbbW \rightarrow [0, 1], \scrD k
XO and \scrD k
XV are inde-
pendent Poisson PPs having intensity functions \alpha (x)\lambda \scrD k
X(x) and (1 - \alpha (x)) \lambda \scrD k
X(x),
respectively.
(M3) For k fixed, \scrD k
Y = \scrD k
YO \cup \scrD k
YS, where the following hold:
(i) (\scrD k
XO, \scrD k
YO) is a marked Poisson PP with a stochastic kernel density \ell (y| x).
(ii) \scrD k
YO and \scrD k
YS are independent finite Poisson PPs where \scrD k
YS has intensity
function \lambda \scrD k
YS .

## p.9 para 4 -- hits: intensity; poisson; prior intensity

Hereafter we abuse notation by writing \scrD X for \scrD k
X. The modeling assumption (M1) allows
us to develop results independently for each homological dimension k and then combine them
using independence. In (M2), the random PD \scrD X is modeled as a Poisson PP with prior
intensity \lambda \scrD X. There are two cases we may encounter for any point x from the prior intensity
due to the nature of PDs.



# R05_NONLINEAR_CONTROL — executed nonlinear comparison

Reading: Ballester, R., Casacuberta, C., & Escalera, S. (2026). Topological data analysis for neural networks. Springer. Canonical graph/radius execution used seeds regression;regularization;generalization;empirical risk. Native result: 82 nodes, 1734 PMI edges, radius 1.790, five radius phrases, two selected paragraphs. Expanded reading covers PDF pages 17–18, 36–39 and 44–45. Regularization and empirical risk are separate from evaluation on other observations; the classification example on page 44 compares topological regularization with non-topological methods. It is not a theorem licensing our environmental regression or the particular quadratic basis.

Rule fixed before the new outcomes: keep six original HM80 models and the three R03 k=12 local corrections. Add the four squares and six pairwise interactions of background concentration, log wind, humidity, and temperature to the existing background design, which retains the original annual harmonics and weekday indicators. Standardize originals and polynomial terms on training data only. Drop zero-variance polynomial columns; fail if any required original continuous predictor is unavailable. Minimize the standardized response sum of squared errors plus 1e-6 times the squared original non-intercept coefficients plus lambda times the squared polynomial coefficients. Lambda=1 is primary; 0.1 and 10 are sensitivities, never selected by lowest test loss. This is a deterministic penalized projection, not a fitted Gaussian response likelihood or a parameter posterior.

Keep the original three forward 56-day windows and 14-day embargo. Reproduce all nine legacy/R03 predictions and responses on exactly matching dates before comparison. These are reused development windows, not untouched validation; contemporaneous covariates are observed inputs, not weather forecasts. The quadratic model supplies one non-topological nonlinear comparator, not a capacity-matched ablation of a persistence-feature model. No persistence-feature model has been fitted here.

Checks: test-response changes cannot change predictions; processing one test row alone cannot change its prediction; legacy predictions must reproduce. Export normal-equation condition numbers and retained feature counts. Nonfinite inputs/predictions, mismatched dates, changed dependencies or note collisions stop execution. The model is not extrapolation-safe merely because its output is finite.

Uncertainty: paired squared-error differences use the same Exp(1) weights on unsplit 14/28-day calendar blocks for every contrast. The ratio of weighted block loss sums to weighted block counts is conditional on fixed predictions and empirical support, under assumed block exchangeability. It omits uncertainty in unseen regimes and training fits. Fewer than 30 blocks retains no-verdict status; 30 is a workflow safeguard, not an independence theorem. Larger counts do not remove development reuse. No causal, source, whole-tensor or topological-inference claim is made.

Native scope: three attached Hudson Hill/510107 daily tables. At lambda=1, NO2 F8 and F9 both have quadratic RMSE 0.701735 versus background 0.766556 and weather-local 0.734984. PM2.5 F8 has quadratic RMSE 1.826807 versus background 1.832674 and weather-local 1.798898. Every native primary 28-day conditional paired-loss interval crosses zero. Two available archived NO2 prediction tables were reproduced numerically; PM2.5 baseline identity here is checked against the prior printed results, while the local 24-case runner checks the full archived R03 tables. Therefore ordinary nonlinear modelling is a live alternative explanation for some gains, not an established universal winner.


# ballester2026_R05.txt -- radius 1.788 (edge length 1/PMI), seeds ['regression', 'regularization', 'generalization', 'empirical risk'], 5 phrases in radius, 2 paragraphs of 610 (R4b), coverage 5/5

## p.12 para 2 -- hits: empirical risk; generalization; training dataset

Fig. 1.1 Diagram showing the usual lifecycle of a neural networkN. First, an
architecturea(N) is selected based on the task to be solved. This architecture is
independent of the learned parametersθ(N) or the specific input data used to train or
test the network. Second, the architecture is trained (T) using a specific training
algorithm, which generally minimizes the empirical risk of a loss functionL evaluated
on the training dataset. Once the network is trained, inference (I) is performed with
data sharing the same distribution as the training data. For trained networks, input and
output spaces gather interesting structures, such as decision regions and boundaries
for classification problems or latent spaces for generative models. Each dashed box is
related to one of the categories in which TDA has been used, namely: (1) Architecture;
(2) Input and output spaces; (3) Internal representations and activations; (4) Training
dynamics and loss functions. The rightmost box depicts decision regions and decision
boundary of the output space
Many components studied within the preceding categories play a pivotal
role in understanding some of the fundamental traits of deep learning, such as
interpretability or the generalization capacity of neural networks. Moreover,
these components inherently exhibit geometrical and topological
characteristics, rendering them exceptionally suitable for the application of
topological analysis methods.

## p.44 para 5 -- hits: regression; regularization

Chen et al. (2019) propose a regularization term to remove weak
connected components from the decision boundary, that is, connected
components enclosing decision regions such that the predictions for their
points are not robust according to the high absolute value criterion. This
regularization term for binary classification tasks can be computed from zero-
dimensional zigzag persistence diagrams induced by φN whenever the neural
network function φN is Morse, which occurs in several neural network
architectures (Kurochkin 2021), and X is a hypercube. This regularization term
was the first to use the differentiability properties of persistent homology,
studied and introduced in parallel by Leygonie et al. (2022) and by Carrière et
al. (2021). The effectivity of the term was studied for a simple kernel logistic
regression, that was compared to other non-deep learning models such as
KNN, logistic regression, or SVM, among others, trained with L1 and L2
regularization terms. The experiments were performed in synthetic and real
datasets, where the real datasets came from the UCI dataset bank (Kelly et al.



# R06_RESPONSE_H0 — finite-graph response persistence

Reading: Chazal, F., & Michel, B. (2021). An introduction to topological data analysis: Fundamental and practical aspects for data scientists. Frontiers in Artificial Intelligence, 4, 667963. Native canonical graph/radius run: seeds sublevel;regression;stability;function; 81 nodes, 957 PMI edges, radius 2.216, 15 radius phrases. Five selected paragraphs were expanded to PDF pages 13–15 and 19–21. Section 5.1 defines the vertex-induced sublevel filtration; Theorem 8 gives bottleneck stability for q-tame functions on a common domain. Section 6 separately states statistical sampling assumptions. These are not supplied merely by computing persistence.

Rules fixed before the diagnostic: reconstruct the background and primary lambda=1 quadratic fits on the original R05 forward training windows; reproduce their held-out predictions but never use test outcomes in graphs or fitted fields. Evaluate both training-fitted fields in training-outcome standard-deviation units. Use the same undirected union-kNN graph for both fields, k=6,12,24 with k=12 primary. Primary metric is Euclidean distance on all training-standardized non-intercept background-design columns, including annual harmonics and weekday indicators. Weather4 is a sensitivity using only background concentration, log wind, humidity, and temperature. It omits calendar coordinates and is not treated as the complete regression domain.

For each graph, compute H0 of the lower-star filtration, where an edge appears at the maximum endpoint value. Repeat on the negative field for superlevel persistence; the reported thresholds in that case belong to the negated field. Elder-rule union-find retains every essential component. Save positive-length and essential intervals; the summary counts finite lifetimes above 1e-10 only as a numerical tolerance, not a significance threshold. Calculate exact finite-diagram bottleneck by thresholded bipartite matching with diagonal matches; essential births are matched separately. Verify dB <= max-vertex absolute field difference on each identical graph. With piecewise-linear extension along edges this is the supremum difference on that finite domain, not a uniform error bound against nature.

Checks: analytic path barcode, diagonal matching, constant field, translation, permutation and random perturbation stability. Invalid input, failed prediction identity or failed stability check stops the run. Store nodes, actual dates, edges, intervals, graph component counts, metric and k. Exact distance construction/sorting is quadratic in point count up to sorting factors; union-find filtration is near-linear in edges after sorting vertices. Graph cycles are not reported as H1: no higher-dimensional complex has been validated for that purpose. This is finite fitted-graph geometry, not population topology, a posterior, a causal effect, a new predictor, or a validated physical-regime detector.

Native result: three available daily tables, eight eligible folds, 192 diagrams and 96 within-graph stability comparisons, including duplicate NO2 F8/F9 fields. All stability checks passed and reconstructed primary RMSEs matched the R05 console. In the late PM2.5 fold, full-design k=12 changes the background/quad positive finite-bar count from 11 to 8; weather4 k=12 changes it from 3 to 4. Corresponding bottlenecks are 0.204494 and 0.137306 in training-outcome SD units. Thus a claim of fewer fitted basins is metric-dependent. More/fewer persistent components does not establish better prediction or a physical source. Parameter and sampling uncertainty remain unmodelled; no inferential verdict is issued.


# chazal2021_response_R06.txt -- radius 2.172 (edge length 1/PMI), seeds ['sublevel', 'regression', 'stability', 'function'], 15 phrases in radius, 4 paragraphs of 253 (R4b), coverage 15/15

## p.20 para 1 -- hits: sets; distance; theorem

independently of the way it is embedded in M. This general
framework includes the more standard approach consisting
in estimating the support with respect to the Hausdorff
distance by restraining the values of ^X to the compact sets
included in M.
The finite set Xnd{X1, . . . , Xn} is a natural estimator of the
support Xμ. In several contexts discussed in the following, Xn
shows optimal rates of convergence to Xμ with respect to
the Hausdorff distance. For some constants a, b > 0, we say
that μ satisfies the (a, b)-standard assumption if for any x ∈Xμ
and any r > 0,
μ(B(x, r)) ≥min arb, 1

.
(6)
This assumption has been widely used in the literature of set
estimation under the Hausdorff distance (Cuevas and Rodríguez-
Casal, 2004; Singh et al., 2009). Under this assumption, it can be
easily derived that the rate of convergence of dgm(Filt(Xn)) to
dgm(Filt(Xμ)) for the bottleneck metric is upper bounded by
O(log n
n )1/b. More precisely, this rate upper bounds the minimax
rate of convergence over the set of probability measures on the
metric space (M, ρ) satisfying the (a, b)-standard assumption on M.
Theorem 10. Chazal et al. (2014) For some positive constants a
and b, let
Pd μ on M | Xμ is compact and ∀x ∈Xμ, ∀r > 0,

μ(B(x, r)) ≥min 1, arb

}.
Then, it holds
sup
μ∈P
E db dgm Filt Xμ



, dgm Filt Xn
(
)
(
)



 ≤C
log n
n

## p.20 para 2 -- hits: function; stability; regression; level sets; results; sets; defined; distance; persistence homology; theorem

1/b
where the constant C only depends on a and b.
Under additional technical assumptions, the corresponding
lower bound can be shown (up to a logarithmic term) (see Chazal
et al. (2014)). By applying stability results, similar consistency
results can be easily derived under alternative generative models
as soon as a consistent estimator of the support under the
Hausdorff metric is known. For instance, from the results of
the study by Genovese et al. (2012) about Hausdorff support
estimation under additive noise, it can be deduced that the
minimax
convergence
rates
for
the
persistence
diagram
estimation are faster than (log n)−1/2. Moreover, as soon as a
stability result is available for some given representation of
persistence, similar consistency results can be directly derived
from the consistency for persistence diagrams.
Estimation of the Persistent Homology of Functions
Theorem 7 opens the door to the estimation of the persistent
homology of functions defined on Rd, on a submanifold of Rd or,
more generally, on a metric space. The persistent homology
of regression functions has also been studied by Bubenik
et al. (2010). The alternative approach of Bobrowski et al.
(2014), which was based on the inclusion map between nested
pairs of estimated level sets, can be applied with kernel
density
and
regression
kernel
estimators
to
estimate
persistence homology of density functions and regression
FIGURE 13 | (A,B) Two persistence diagrams for two configurations of MBP. (C) MDS configuration for the matrix of bottleneck distances. (D) Persistence diagram
and confidence region for the persistence diagram of an MBP.
Frontiers in Artificial Intelligence | www.frontiersin.org
September 2021 | Volume 4 | Article 667963
20
Chazal and Michel
An Introduction to TDA

## p.21 para 1 -- hits: sublevel; function; stability; level sets; sublevel sets; distance function; results; sets; filtration; point cloud; defined; distance

functions. Another direction of research on this topic
concerns various versions of robust TDA. One solution is
to study the persistent homology of the upper-level sets of
density estimators (Fasy et al., 2014b). A different approach,
more closely related to the distance function, but robust to
noise, consists in studying the persistent homology of the
sublevel sets of the distance to measure defined in Section 4.4
(Chazal et al., 2017).
6.2 Statistic of Persistent Homology
Computed on a Point Cloud
For many applications, in particular when the support of the
point cloud is not drawn on or close to a geometric shape,
persistence diagrams can be quite complex to analyze. In
particular,
many
topological
features
are
closed
to
the
diagonal. Since they correspond to topological structures that
die very soon after they appear in the filtration, these points are
generally considered as noise (see Figure 13 for an illustration).
Confidence regions of persistence diagrams are rigorous answers
to the problem of distinguishing between the signal and the noise
in these representations.
The stability results given in Section 5.7 motivate the use of
the bottleneck distance to define confidence regions. However,
alternative distances in the spirit of Wasserstein distances can be
proposed too. When estimating a persistence diagram dgm with
an estimator 
dgm, we typically look for some value ηα such that
P db 
dgm, dgm) ≥ηα) ≤α,


for α ∈(0, 1). Let Bα be the closed ball of radius α for
the bottleneck distance, centered at 
dgm in the space of
persistence diagrams. Following Fasy et al. (2014b), we can
visualize the signatures of the points belonging to this ball in
various ways. One first option is to center a box of a side length of
2α at each point of the persistence diagram 
dgm. An alternative
solution is to visualize the confidence set by adding a band at
(vertical) distance ηα/2 from the diagonal (the bottleneck distance
being defined for the l∞norm) (see Figure 13 for an illustration).
The points outside the band are then considered as significant
topological features (see Fasy et al. (2014b) for more details).
Several methods have been proposed in the study by Fasy et al.
(2014b) to estimate ηα in different frameworks. These methods
mainly rely on stability results for persistence diagrams;
confidence sets for diagrams can be derived from confidence
sets in the sample space.
Subsampling Approach
This method is based on a confidence region for the support K of
the distribution of the sample in the Hausdorff distance. Let ~Xb be
a subsample of size b drawn from the sample ~Xn, where b   o(n/
logn). Let qb(1 −α) be the quantile of the distribution of
Haus( ~Xb, Xn). Take ^ηαd2^qb(1 −α), where ^qb is an estimation
qb(1 −α) using a standard Monte Carlo procedure. Under a (a, b)
standard assumption and for an n large enough, Fasy et al.
(2014b) showed that
P db dgm(Filt(K)), dgm Filt Xn
(
)
(
)

	 > ^ηα)

≤PHaus K, Xn
(
) > ^ηα ≤α + O b
n

## p.21 para 2 -- hits: function; stability; results; sets; filtration; defined

1/4
.
Bottleneck Bootstrap
The stability results often lead to conservative confidence sets. An
alternative strategy is the bottleneck bootstrap introduced in the study
by Chazal et al. (2016b). We consider the general setting where a
persistence diagram 
dgm is defined from the observation (X1, ... , Xn)
in a metric space. This persistence diagram corresponds to the
estimation of an underlying persistence diagram dgm, which can be
related,forinstance,tothesupportofthemeasure,ortothesublevelsets
of a function related to this distribution (for instance, a density function
when the Xi’s are in Rd). Let (X*
1, ... , X*
n) be a sample from the
empirical measure defined from the observations (X1, ... , Xn). Let also

dgm
* be the persistence diagram derived from this sample. We can then
take for ηα the quantity ^ηα defined by
FIGURE 14 | (A) First three landscapes for zero-homology of the alpha shape filtration defined for a time series of acceleration of Walker A. (B) Variable importances
of the landscape coefficients for the classification of walkers. The first 3,000 coefficients correspond to the three landscapes of dimension 0 and the last 3,000
coefficients to the three landscapes of dimension 1. There are 1,000 coefficients per landscape. Note that the first landscape of dimension 0 is always the same using the
Rips complex (a trivial landscape), and consequently, the corresponding coefficients have a zero-importance value.
Frontiers in Artificial Intelligence | www.frontiersin.org
September 2021 | Volume 4 | Article 667963
21
Chazal and Michel
An Introduction to TDA



## R08_EXECUTION_LANE

Executed the published R08 fixed-graph block-weight sensitivity specification across all 24 R05 cases, last fold only, 200 shared block-weight draws per 14/28-day setting. Summary: met/field_weight_R08_exec/summary.csv. Conditional perturbation summaries are not population confidence or a parametric response posterior. R07 warnings and visual review remain open; no TeX or PDF promoted.


## R09_FULL_CASE_SYNTHESIS

Verified all R08 cached draw, summary and prediction files and recomputed both 0.95 perturbation quantiles. Paired last-fold prediction scores and sensitivity ratios: met/R09_synthesis/paired_results.csv. F8/F9 equality was checked before display collapse; no independence across roads is assumed. Native Maroulas reading examined M1-M3 and Theorem 3.1; the local pass reruns established Chazal graph/radius reading. No point-process posterior or population confidence is claimed. TeX panel and PDF figure staged only; R07 warnings and visual review remain unresolved.


## HN1-HN30 CONSOLIDATION (HN31, 2026-11-08 04:05 CST / 05:05 ET)

The HN1-HN30 entries below were written to side files (`READING_NOTES_v1_add_HN*.md`) and never appended here, contrary to the standing directive (CH11). They are appended verbatim in numeric order; the side files remain as provenance. No text is edited.


<!-- appended verbatim from READING_NOTES_v1_add_HN.md -->

# READING_NOTES_v1_add_HN.md — lane HN, CEAR v1.0.39, 2026-11-01 20:45 CST (21:45 ET)
Private speech. Graph runs: hh_reading_graph.py v0.5.6, seeded PageRank, lift >= 1.2. Regenerate graph CSVs with:
  python hh_reading_graph.py text_lit/HN/ballester2026_tda.txt --root text_lit --tag HN_tda --seed "persistence diagram;bottleneck distance;vietoris-rips;mapper;betti curve;stability" --terms "persistence module;filtration;simplicial complex;barcode;wasserstein;homology;point cloud;nerve;cover;clustering;landscape;persistence image;zigzag;weighted graph;dissimilarity"
  python hh_reading_graph.py text_lit/HN/zhao2014_fbcp.txt --root text_lit --tag HN_fbcp --seed "missing entries;tensor rank;sparsity-inducing prior;predictive distribution" --terms "factor matrices;hyperparameters;noise precision;variational bayesian;lower bound;khatri-rao;automatic rank determination;gamma distribution;student;cp rank;overfitting;mixture priors;observed entries;posterior covariance;latent factors"
  python hh_reading_graph.py text_lit/HN/dryden2016_shape_ch9_18.txt --root text_lit --tag HN_shape --seed "tangent space;procrustes;bootstrap test;persistent homology" --terms "mean shape;hotelling;mahalanobis;permutation test;covariance matrix;generalized inverse;regularization;landmarks;centroid size;principal components;object data;manifold;frechet mean;stratified space;topological data analysis"
(text files: pypdf extraction with '=== p.N ===' markers; Dryden pages 214-226 and 419-426 only.)

## HN-R1  Ballester, Casacuberta & Escalera (2026) Topological Data Analysis for Neural Networks, SpringerBriefs CS, ch. 3
Seeds: persistence diagram; bottleneck distance; vietoris-rips; mapper; betti curve; stability. 105 pages, 68 nodes, 1077 PMI edges. Lift leaders: bottleneck distance 7.02, betti curve 3.63, stability 3.41, filtration 1.35, zigzag 1.25. Top PMI edges: nerve–cover 4.83, landscape–persistence image 4.27, zigzag–stability 4.02.
- "a point cloud is a finite set P equipped with a symmetric function d: P×P→R̄ such that d(x,x) ≤ d(x,y) for all x,y ∈ P, called a dissimilarity. The Vietoris–Rips filtration associated with a point cloud (P,d) is defined as VR_t(P,d) = {σ ⊆ P : σ ≠ ∅, diam(σ) ≤ t}" (§3.1.4). → d_A, d_G, d_R are dissimilarities in this sense; a Jaccard distance on availability sets is a legitimate VR input.
- "The lack of an edge between two vertices is encoded as an infinite distance" (§3.1.5). → structurally absent site–variable pairs enter the response filtration as ∞, never as 0 (directive 2).
- Bottleneck: W_∞(D1,D2) = inf_γ sup_x ‖x − γ(x)‖_∞ over bijections with diagonals of countable multiplicity (§3.1.7). Implemented exactly in hh_tensor_topology_v1.py (threshold bisection + bipartite matching).
- "Persistence diagrams are not used directly for data analysis due to their lack of a suitable structure for statistical inference. Instead, persistence summaries are used" (§3.1.8: total persistence, Betti curve, landscape, persistence image). → vectorise via Betti curves before any Bayesian grading.
- Mapper = nerve of a cover of the filter image; homotopy equivalence needs a good cover (§3.2). → Mapper on an (hour-of-day, wind-sector) filter is the candidate comparable summary of directive 5; good-cover condition not checkable on 4 sites, deferred.
- Complexity: H0 via MST O(e α(e,n)); H1+ O(n^ω) time, O(n²) memory in simplices (ch. 8). → site-level complexes cheap; hour-level complexes (n ≈ 2 700) restricted to H0 or subsampled.

## HN-R2  Zhao, Zhang & Cichocki (2014) Bayesian CP Factorization of Incomplete Tensors with Automatic Rank Determination, arXiv 1401.6497v2
Seeds: missing entries; tensor rank; sparsity-inducing prior; predictive distribution. 71 nodes, 629 edges. Lift leaders: sparsity-inducing prior 4.15, predictive distribution 3.69, tensor rank 3.61. Top edge: automatic rank determination–sparsity-inducing prior 3.93.
- "a sparsity-inducing prior is specified over these hyperparameters, resulting in it being possible to achieve automatic rank determination as a part of the Bayesian inference process. This technique is related to automatic relevance determination (ARD)" (§3.1). Prior: a_r^(n) ~ N(0, Λ^{-1}), λ_r ~ Ga(c0,d0) shared across modes; τ ~ Ga(a0,b0); all hyper-hyper-parameters 1e-6.
- Eqs 17/25/29 (VB updates) and eq. 35 predictive "Student's t-distribution Y | Y_Ω ~ T(Ỹ, S, ν_y)", ν_y = 2a_M, implemented in fbcp(). Self-test: 10×10×8 rank-3, 40 % missing, SNR 20 dB → eff. rank 3, RSE(missing) 0.050, 90 % coverage 0.906, 13 iterations.
- "the determination of the tensor rank depends primarily on the number of observed entries and the true tensor rank"; detection 44 % at missing ratio 0.9. → CEAR panel ≈ 11 % missing per site: reliable regime.
- Complexity O(N R² M + R³ Σ I_n), linear in observed entries → full 4 × 11 700 × 3 panel feasible; --max-hours 4000 default for a first pass.

## HN-R3  Dryden & Mardia (2016) Statistical Shape Analysis, 2nd ed., §9.1 and §18.3
Seeds: tangent space; procrustes; bootstrap test; persistent homology. 62 nodes, 433 edges. Lift leaders: persistent homology 18.9 (single page), procrustes 3.37, bootstrap test 3.31, tangent space 2.69.
- "The permutation test requires the assumption that the groups of data are exchangeable under H0, so for example the covariance matrices must be equal in both groups, but the bootstrap test is less restrictive" (§9.1.3). → route-shape contrasts by HOLC grade use the bootstrap under H0 with group means translated to the pooled mean.
- Regularisation when q > n: add 1e-6·I before inversion, or PCA truncation "although there are obvious dangers, particularly if a true group difference is orthogonal to the first few PCs" (§9.1.5). → same caution for covariate-state PCA before Mapper.
- §18.3: "topological features (e.g. number of holes, Betti numbers) are recorded as a filtration of simplicial complexes is applied to the dataset"; cites Turner et al. (2014) persistent homology transform as a sufficient statistic for shape. → Procrustes needs labelled landmarks (resampled route vertices); PH does not; the two are complementary.

## HN-R4  Taylor, Twining & Davies (2008) Statistical Models of Shape, ch. 2 — skimmed: KPCA pseudo-density (eq. 2.95) and the warning (fn. 6) that bounding KPCA components as in linear PCA is invalid. Queued for a graph run.

## Wish list (APA)
Chazal, F., de Silva, V., Glisse, M., & Oudot, S. (2016). The structure and stability of persistence modules. Springer.
Turner, K., Mukherjee, S., & Boyer, D. M. (2014). Persistent homology transform for modeling shapes and surfaces. Information and Inference, 3(4), 310–344.
Bubenik, P. (2015). Statistical topological data analysis using persistence landscapes. JMLR, 16, 77–102.
Carrière, M., & Oudot, S. (2018). Structure and stability of the one-dimensional Mapper. FoCM, 18(6), 1333–1396.
Amaral, G. J. A., Dryden, I. L., & Wood, A. T. A. (2007). Pivotal bootstrap methods for k-sample problems in directional statistics and shape analysis. JASA, 102(478), 695–707.


<!-- appended verbatim from READING_NOTES_v1_add_HN3.md -->

# READING_NOTES_v1_add_HN3.md — lane HN, CEAR v1.0.39, 2026-11-01 21:15 CST (22:15 ET)
Private speech. Tools: hh_reading_graph.py v0.5.6 then hh_reading_radius.py v0.1.2 (edge length 1/PMI, radius = 2 x median edge, paragraphs as units). Outputs: text_lit/graph/*HN_ssm*, *HN_fbcp* (nodes, edges, radius csv+md). Regenerate: pypdf extraction of Taylor pp. 21-60 to text_lit/HN/taylor2008_shape_ch2.txt; graph --tag HN_ssm --seed "kernel principal component;pseudo-density;mahalanobis distance;proximity to data"; radius same seeds --maxpar 5; FBCP radius --seed "initialization;tensor rank;sparsity-inducing prior" --maxpar 4.

## HN-R5  Taylor, Twining & Davies (2008) Statistical Models of Shape, ch. 2 (PDF pp. 21-60) — graph + radius
Seeds: kernel principal component; pseudo-density; mahalanobis distance; proximity to data. 68 nodes, 534 PMI edges. Lift: pseudo-density 13.5, mahalanobis distance 11.8, proximity to data 8.5, density 2.97, kpca 1.58. Radius 0.950; 5 of 190 paragraphs cover 5 of 6 radius phrases.
Quoted paragraphs (p.39): "A general proximity-to-data measure is then of the form f^(m)(b) ∝ (Σ_α Ψ_α(b)Ψ_α(b))^(m/2) … where m = 2 … the proximity-to-data measure can be exactly normalized, giving the pseudo-density p̂(b) = (1/A) Σ_{i,j} Σ_α n_i^(α) n_j^(α) K(b,b^(i)) K(b,b^(j))" (eq. 2.95), with scaled components Ψ_α = λ_α Φ_α because the raw KPCA component is bounded by |Φ_α|² ≤ 1/λ_α and would weight the leading modes least. "It has been shown, with the aid of exactly-solvable data distributions, that this does indeed provide a smoothed estimate of the data density, with the kernel width σ acting as a smoothing parameter."
→ CEAR use: a KPCA pseudo-density on the covariate-state point cloud (u, v, stability class, hour-of-day encodings) is the covariate-state geometry summary of directive 3 and a principled proximity-to-data score for the hours the response model is asked to predict; fn. 6 (bounding KPCA components as in linear PCA is invalid) forbids the naive ellipsoid gate.

## HN-R6  Zhao, Zhang & Cichocki (2014) — radius pass on the initialisation question raised by TL's run
Seeds: initialization; tensor rank; sparsity-inducing prior. Radius 1.139; 4 of 98 paragraphs cover 7 of 7 phrases. p.7 §3.2.5: "The variational Bayesian inference is guaranteed to converge only to a local minimum. To avoid getting stuck in poor local solutions, it is important to choose an initialization point … The other [strategy] is set to A^(n) = U^(n) Σ^(n)^{1/2}, where U^(n) denotes the left singular vectors and Σ^(n) the diagonal singular values matrix, obtained by SVD of mode-n matricization of tensor Y. The covariance matrix V^(n) is simply set to I." §5.1.2: SVD initialisation is slightly better than random for rank detection.
→ This is the exact failure of fbcp.json at d43fb047 (rse_obs 1.000, eff_rank 8→1 in three sweeps, all λ ≈ 1.01): random N(0,I) start on a window that is almost entirely unobserved. Fix in v1.2 (patch_tensor_topology_v012b.py).

Wish list (APA): Twining, C. J., & Taylor, C. J. (2003). The use of kernel principal component analysis to model data distributions. Pattern Recognition, 36(1), 217–227. [pseudo-density source, ref. 185 of the chapter]


<!-- appended verbatim from READING_NOTES_v1_add_HN5.md -->

# READING_NOTES_v1_add_HN5.md — lane HN, CEAR v1.0.39, 2026-11-01 22:10 CST (23:10 ET)
Private speech. hh_reading_graph.py + hh_reading_radius.py on text_lit/HN/ballester2026_tda.txt, tag HN_tda2.

## HN-R7  Ballester, Casacuberta & Escalera (2026) §3.1.8 Persistence summaries — graph seeds: betti curve; persistence landscape; persistence image; stability theorem. Radius 0.887; 2 of 610 paragraphs cover 4 of 4 radius phrases. Top PMI edges: persistence landscape–persistence image 5.12, wasserstein–total persistence 4.13, betti curve–evolution betti 4.02.
Quoted (p.29 para 7): "The most frequently used vector-valued summaries are Betti curves, persistence landscapes, and persistence images … the Betti curve of D is the graph of the function β: R → N defined as β(t) = |{i ∈ I : b_i ≤ t ≤ d_i}|." (p.26 para 1): "a representative n-cycle ζ can be associated with each point (b,d) in homological degree n, so that b is the birth parameter of ζ and d is the value at which ζ becomes a boundary."
→ For CEAR: β(t) on the H0 diagrams is a step function of the merge scale; it is the object the Bayesian bootstrap can weight, and the one the manuscript can draw beside the barcodes with its block-bootstrap band (HN-M11). Landscapes (Bubenik 2015) are the alternative when H1 is non-empty; for four sites H1 is empty, so β suffices.
Regenerate: graph --tag HN_tda2 --seed "betti curve;persistence landscape;persistence image;stability theorem" --terms "bottleneck distance;wasserstein;total persistence;vectorization;statistical inference;tent function;gaussian;kernel;barcode;sublevel"; radius same text, seeds "betti curve;persistence landscape;persistence image" --maxpar 4.


<!-- appended verbatim from READING_NOTES_v1_add_HN6.md -->

# READING_NOTES_v1_add_HN6.md — lane HN, CEAR v1.0.39, 2026-11-02 07:55 CST (08:55 ET)
Private speech. hh_reading_graph.py + hh_reading_radius.py on text_lit/HN/zhao2014_fbcp.txt, tag HN_fbcp3.

## HN-R8  Zhao, Zhang & Cichocki (2014) §4 Mixture factor priors and §5.2 — seeds: fourth-order tensor; mixture priors; local similarity; adjacent rows. Radius 1.149; 3 of 98 paragraphs cover 4 of 4 phrases. Top PMI edge: local similarity–low-rank assumption 4.56.
Quoted (p.12 para 3): "These results demonstrate the effectiveness of mixture priors and advantages when the local similarity is taken into account in addition to the low-rank assumption." (§4, from the graph pages): the mixture prior writes each factor row as a mixture over neighbouring rows with weights w_{ik} ∝ exp(−|i−k|²/σ²); with μ_k = 0 the posterior mean becomes E[A^(n)] ← W E[A^(n)] with the covariance unchanged, and "the inference of all other variables do not need any changes." FBCP-MP improves RSE from 0.1209 to 0.0986 at 70 % missing and from 0.2420 to 0.1566 at 95 % on natural images (Table 2).
→ CEAR: the adjacent-row smoothing is the paper's own remedy for residual dependence between neighbouring indices (our lag-1 ACF); implemented natively as smooth_modes on the day mode of the 4-way fixture, where it did not help (HN-M12). It remains the candidate for the hour mode of the 3-way tensor once the vinit fix has been run on the real panel. The facial-image experiment (§5.3) is the paper's 4th-order case (pixels × person × pose × illumination, R initialised at 100, inferred rank 98–100) — their 4-way success is on a near-full-rank tensor, which says nothing about a 4-way rank-2 case; our fixture failure is therefore not contradicted by the paper, only unexplained by it.
Regenerate: graph --tag HN_fbcp3 --seed "fourth-order tensor;mixture priors;local similarity;adjacent rows" --terms "multilinear;mode-n;khatri-rao;facial;pose;illumination;computational complexity;linear complexity"; radius --seed "fourth-order tensor;mixture priors;local similarity" --maxpar 3.


<!-- appended verbatim from READING_NOTES_v1_add_HN7.md -->

# READING_NOTES_v1_add_HN7.md — lane HN, CEAR v1.0.39, 2026-11-02 10:10 CST (11:10 ET)
Private speech. hh_reading_graph.py + hh_reading_radius.py on ballester2026_tda.txt, tag HN_tda3.

## HN-R9  Ballester et al. (2026) §3.1.7 stability and distances — seeds: stability; bottleneck distance; lipschitz; perturbation. Radius 1.036; 4 of 610 paragraphs cover 4 of 4 radius phrases. Top edge of note: noise–topology divergence 3.82.
Quoted (p.29 para 3): "The bottleneck distance between two persistence diagrams D1 and D2 is W_∞(D1,D2) = inf_η sup_{x∈D1^Δ} ‖x − η(x)‖_∞, where D1^Δ and D2^Δ denote the persistence diagrams supplemented with their diagonals … and η ranges over all possible bijections of multisets, where points in Δ have countably infinite multiplicity." (p.26 para 2): zigzag modules "share a good amount of properties with ordinary persistence modules, such as their unique representation by persistence diagrams or their stability (Cohen-Steiner et al. 2007; Botnan and Lesnick 2018), under mild assumptions."
→ CEAR: the stability theorem (Cohen-Steiner, Edelsbrunner & Harer 2007) is what licenses the block-bootstrap band on β_0: a perturbation of the distance matrix by δ in sup norm moves the H0 diagram by at most δ in bottleneck distance, so the bootstrap spread of d_R (its sup-norm spread across resamples) upper-bounds the diagram spread. Written into the v1.5 docstring as the reason the band is a stability statement and not a posterior. Wish list (APA): Cohen-Steiner, D., Edelsbrunner, H., & Harer, J. (2007). Stability of persistence diagrams. Discrete & Computational Geometry, 37(1), 103–120. [in repo literature as '2014 Persistence stability for geometric complexes.pdf' is Chazal et al. 2014, the geometric-complex generalisation; both should be cited.]
Regenerate: graph --tag HN_tda3 --seed "stability;bottleneck distance;lipschitz;perturbation" --terms "hausdorff;gromov;interleaving;wasserstein;persistence module;noise;robust;sublevel set"; radius --seed "stability;bottleneck distance" --maxpar 3.


<!-- appended verbatim from READING_NOTES_v1_add_HN9.md -->

# READING_NOTES_v1_add_HN9.md — lane HN, CEAR v1.0.39, 2026-11-02 14:05 CST (15:05 ET)
Private speech. hh_reading_graph.py + hh_reading_radius.py on dryden2016_shape_ch9_18.txt, tag HN_shape2.

## HN-R10  Dryden & Mardia (2016) §9.1.3 Permutation and bootstrap tests — seeds: bootstrap test; permutation test; exchangeable; common mean. Radius 0.903; 2 of 86 paragraphs cover 2 of 2 radius phrases. Top PMI edges: replace true–with replacement 4.23, resample–without replacement 3.72.
Quoted (p.221 para 3): "with the null hypothesis H0 that the groups have equal mean shapes. The permutation test requires the assumption that the groups of data are exchangeable under H0, so for example the covariance matrices must be equal in both groups, but the bootstrap test is less restrictive." (§9.1.3, continuing): the bootstrap samples each group with replacement after translating each group to a common mean so that sampling is carried out under H0.
→ CEAR: the Betti L1 statistic is a one-sample functional of one series of blocks, so no exchangeability between groups is at issue; the 168-h block bootstrap (and its Bayesian-bootstrap twin with Dirichlet block weights) is the admissible interval. Where a two-filtration contrast is framed as two groups (e.g. weekday vs weekend response filtrations later), the Dryden–Mardia rule applies: translate both to a common mean before resampling, or use the bootstrap rather than the permutation when covariances differ.
Regenerate: graph --tag HN_shape2 --seed "bootstrap test;permutation test;exchangeable;common mean" --terms "resample;replications;p-value;regularization;isotropic;procrustes residuals"; radius --seed "bootstrap test;permutation test" --maxpar 3.


<!-- appended verbatim from READING_NOTES_v1_add_HN10.md -->

# READING_NOTES_v1_add_HN10.md — lane HN, CEAR v1.0.39, 2026-11-02 14:25 CST (15:25 ET)
Private speech. hh_reading_graph.py + hh_reading_radius.py on ballester2026_tda.txt, tag HN_tda4.

## HN-R11  Ballester et al. (2026) §3.1.8 total persistence and p-norms; §6 representation topology divergence — seeds: persistence landscape; tent function; statistical inference; total persistence. Radius 1.042; 4 of 610 paragraphs cover 6 of 7 radius phrases. Top edges: total persistence–topology divergence 4.51, persistence landscapes–persistence images 4.56.
Quoted (p.29 para 6): "The total persistence of a persistence diagram D is the sum of the lifetimes of the non-infinity points: TP(D) = Σ_i (d_i − b_i), and, for p ≥ 1, the p-norm is a generalization of total persistence given by ‖D‖_p = (Σ_i (d_i − b_i)^p)^{1/p}." (p.75 para 4): "representation topology divergence … is defined as the average of two total persistences, RTD_1(d_1,d_2) and RTD_1(d_2,d_1), calculated from one-dimensional persistence diagrams of the Vietoris–Rips filtrations of the point clouds (V_{1,2}, d_{1,2}) and (V_{2,1}, d_{2,1})" built by duplicating the vertex set and setting cross distances to the minimum of the two metrics.
→ CEAR: for H0 on four sites, total persistence equals the sum of the three finite deaths — TP(d_A) = 0.400 and TP(d_R) = 0.379 for PM2.5, 0.400 and 0.949 for NO2 at d43fb047 — a one-number companion to the L1 of Betti curves and the right scalar to Bayesian-bootstrap beside it. RTD is the construction for comparing two metrics on the SAME vertex set (support vs response, or two tertiles of truck traffic), which is exactly the HN-M22 contrast; it is H1-based and so vacuous at four sites, but it becomes the instrument once hours (not sites) are the vertices. Queued.
Wish list (APA): Barannikov, S., Trofimov, I., Sotnikov, G., Trimbach, E., Korotin, A., Filippov, A., & Burnaev, E. (2022). Representation topology divergence: A method for comparing neural network representations. ICML 2022. [RTD source; verify DOI via hh_refverify before citing]
Regenerate: graph --tag HN_tda4 --seed "persistence landscape;tent function;statistical inference;total persistence" --terms "landscape;k-th maximum;piecewise linear;banach;mean;confidence;bubenik"; radius --seed "persistence landscape;tent function;total persistence" --maxpar 3.


<!-- appended verbatim from READING_NOTES_v1_add_HN12.md -->

# READING_NOTES_v1_add_HN12.md — lane HN, CEAR v1.0.39, 2026-11-03 09:50 CST (10:50 ET)
Private speech. hh_reading_graph.py + hh_reading_radius.py on ballester2026_tda.txt, tag HN_tda5.

## HN-R12  Ballester et al. (2026) §3.2 Mapper — seeds: mapper; cover; overlap; filter function; reeb graph. Radius 0.823; 3 of 610 paragraphs cover 6 of 7 radius phrases. Top edges: overlap–filter function 4.42, mapper algorithm–output spaces 4.32.
Quoted (p.31 para 3): "Given a topological space X and a covering U = {U_i} of X, the nerve of U is defined as the simplicial complex N(U) whose set of vertices is I and where a family is a simplex of N(U) if and only if ∩ U_{i_r} ≠ ∅. For good coverings (i.e., open coverings whose sets and their non-empty finite intersections are contractible), the geometric realization of N(U) is homotopy equivalent to X." (p.31 para 4): "The Mapper algorithm has the following ingredients as input: 1. A dataset D …; 2. A filter function f: D → R^d, where d = 1 or d = 2 in most use cases; 3. A finite cover U of Im(f) consisting of overlapping open sets; 4. A clustering algorithm, such as DBSCAN." (p.31 para 5): "Mapper is most often applied using filter functions f: D → R and choosing covers U consisting of intervals with a fixed percentage of overlap p."
→ CEAR: construction fixed in HN-M29 (filter = hour-of-day × wind direction on hours as points of the receptor space; p = 0.3; DBSCAN). The good-cover condition is the reason the output is exploratory; stability across p and resolution is the check that replaces it.
Regenerate: graph --tag HN_tda5 --seed "mapper;cover;overlap;filter function;reeb graph" --terms "nerve;clustering;dbscan;intervals;resolution;gain;good cover;homotopy"; radius --seed "mapper;cover;filter function" --maxpar 3.


<!-- appended verbatim from READING_NOTES_v1_add_HN13.md -->

# READING_NOTES_v1_add_HN13.md — lane HN, CEAR v1.0.39, 2026-11-03 10:10 CST (11:10 ET)
Private speech.

## HN-R13  No new graph/radius run this turn: the budget went to the hour-of-day control that the tertile result required before it could be read (HN-M32), and the sandbox was reset mid-turn. HN-R12 (Mapper, this morning) stands as the latest reading. Owed next turn: Karner, Eisinger & Niemeier (2010) near-road synthesis (text_lit/karner2010_nearroad_excerpt.txt, seeds: distance to background; heavy-duty; diurnal; wind direction) — the source for whether an afternoon decoupling of a near-road receptor has a dispersion reading (mixing-height growth) independent of traffic.


<!-- appended verbatim from READING_NOTES_v1_add_HN15.md -->

# READING_NOTES_v1_add_HN15.md — lane HN, CEAR v1.0.39, 2026-11-03 10:40 CST (11:40 ET)
Private speech. Source: text_lit/excerpts/karner2010_background.md (repo), re-paged to text_lit/HN/karner2010_background.txt; hh_reading_graph.py v0.5.6 and hh_reading_radius.py v0.1.2 fetched from the repo into the sandbox this turn (the attached copies had rotated out of the chat — see HN-M35).

## HN-R14  Karner, Eisinger & Niemeier (2010) Near-roadway air quality: synthesizing the findings from real-world data — graph seeds: distance to background; edge normalization; presunrise; daytime; PM2.5. 8 pages, 27 paragraphs; lift leaders presunrise / daytime / PM2.5 17.5 (single-paragraph seeds), distance to background 3.61, edge normalization 3.40, background normalization 1.50. Top PMI edges: distance to background–background normalized 2.56, reach background–background normalized 2.05. Radius 3.231; 3 of 27 paragraphs cover 8 of 8 radius phrases.
Quoted. (p.1) "Changes in pollutant concentrations with increasing distance from the road fell into one of three groups: at least a 50% decrease in peak/edge-of-road concentration by 150 m …; consistent decay or change over the entire distance range (e.g., benzene, nitrogen dioxide); or no trend with distance (e.g., particulate matter mass concentrations)." (p.5, edge-normalised table) "PM2.5 22 percent decrease by 986 m, did not reach background." (p.8) "the influence of the roadway on air pollution concentrations decays to background between 115-570 m according to edge normalization and between 160-570 m based on background normalization. Edge-of-road concentrations were elevated from 1.7-20 times above background." (p.8) "nighttime or presunrise conditions can lengthen, to perhaps two or three thousand meters, the distance at which near-road pollutant concentrations decay to background … daytime near-road concentrations are generally indistinguishable from background within several hundred meters from the road."
→ CEAR reading of the within-hour tertile result (HN-M36). PM2.5 mass is the one pollutant class Karner places in 'no trend with distance': its near-road increment is small (1.3× for PM10, 22 % over 986 m for PM2.5) and daytime receptors a few hundred metres from a road sit at background. Our receptors are 2–9 km from the terminal and hundreds of metres from Louisville Road and Brampton Road. A daytime coupling of the mainland receptors with traffic volume therefore cannot be a near-road PM2.5 mass plume in Karner's sense; it is the urban-background co-movement of PM2.5 with activity (traffic volume as a proxy for the daytime urban source mix and for mixing-layer state), which is why total volume carries it and the allocated heavy share adds nothing. Presunrise and night are where Karner's review would place a truck-specific receptor signal (2–3 km reach under stable air) — the night hours our tertile design excluded by rule T3. Consequence: the night/presunrise heavy contrast is the next design, with the HN-M25 stability conditioning as its companion.
Wish list (APA): Hu, S., Fruin, S., Kozawa, K., Mara, S., Paulson, S. E., & Winer, A. M. (2009). A wide area of air pollutant impact downwind of a freeway during pre-sunrise hours. Atmospheric Environment, 43(16), 2541–2549. [already in repo literature as '2009 wide area of air pollutant impact…'; graph-read in lane hu86b]


<!-- appended verbatim from READING_NOTES_v1_add_HN16.md -->

# READING_NOTES_v1_add_HN16.md — lane HN, CEAR v1.0.39, 2026-11-03 12:55 CST (13:55 ET)
Private speech. Order of work this turn: reading first (HN-M35 remedy). hh_reading_graph.py and hh_reading_radius.py were not attached; fetched from the repo into the sandbox (verbatim main(), selftest bodies omitted); source text: text_lit/excerpts/venkatram2006_ascii.md re-paged to text_lit/HN/venkatram2006_linesource.txt (the finite-line-source paper is the dispersion basis of the manuscript's line-source weight).

## HN-R15  Venkatram & Horst (2006) Approximating dispersion from a finite line source, Atmos. Environ. 40, 2401–2408 — graph seeds: effective distance; wind angle; stability class; insensitive to the wind direction. 8 pages, 11 paragraphs. Lift: 'insensitive to the wind direction' 19.7 (single sentence), stability class 5.88, wind angle 3.40, stability 3.38, briggs 2.49. Top PMI edges: briggs–stability 2.75, plume spread–vertical 2.46, sigma y–downwind distance 2.06. Radius 2.976; 3 of 11 paragraphs cover 10 of 10 radius phrases.
Quoted. (p.1) "The Luhar Esplin (LE) approximation is equivalent to replacing the varying source receptor distances in the integral … by an effective distance along the wind direction between the receptor and the line source. This approximation performs poorly when the wind approaches a direction parallel to the line source." (p.3) "Notice that the wind direction has two effects. The dilution wind speed becomes U cos θ … At the same time the vertical and horizontal plume spreads are evaluated at an oblique distance Xr over cos θ … the concentration is relatively insensitive to the wind direction because the decrease in the normal wind speed is compensated by the increase in the effective sigma z … if sigma z grows linearly with downwind distance, the concentration becomes independent of the wind direction." (p.6) "For class A B, the errors of the HV model are often larger than those for class D and comparable to those for the LE model" (p.7).
→ CEAR. (i) The insensitivity to wind angle at small receptor distance means that a receptor close to a long road responds to the road's emission and to the normal wind component, not to the bearing — so a bearing-based 'port sector' is the wrong stratifier for a road source, which agrees with the sector null of HN-M25 (the sector did not change the receptor topology). (ii) The dilution factor is U cos θ, so a low-wind afternoon (U small) is the regime in which a road signal is largest and where the HV approximation is least reliable for unstable classes A–B — exactly the cells (15–19 local, PG 1–3, low wind) in which Hudson decouples (HN-M38). (iii) The paper's validity range is receptors within one source length of the line; our counters-to-receptor distances are kilometres, outside it, so the paper licenses the structure of the dilution weight and not a numerical kernel at the receptors.
Wish list (APA): Calder, K. L. (1973). On estimating air pollution concentrations from a highway in an oblique wind. Atmospheric Environment, 7(9), 863–868. Esplin, G. J. (1995). Approximate explicit solution to the general line source problem. Atmospheric Environment, 29(12), 1459–1463. [both cited in the paper; verify via hh_refverify before use]
Regenerate: graph --tag HN_venk --seed "effective distance;wind angle;stability class;insensitive to the wind direction" --terms "line source;sigma z;sigma y;dilution wind speed;oblique distance;plume spread;Briggs;neutral;crosswind;downwind distance" --maxdf 1.0; radius --seed "effective distance;wind angle;stability class" --maxpar 3.


<!-- appended verbatim from READING_NOTES_v1_add_HN17.md -->

# READING_NOTES_v1_add_HN17.md — lane HN, CEAR v1.0.39, 2026-11-05 15:35 CST (16:35 ET)
Private speech. Remote head at this chat's intake: 20dcdfb3 (RESULTS_INTEGRATION). Source staged from Dropbox (Tim L's audio-textbooks!/…/CS8903_CEAR), excerpted to text_lit/repo/venkatram2013_excerpt.txt (14 746 chars, sha256 7a98d1b382e05744…), graph + radius run natively (hh_reading_graph.py v0.5.6, hh_reading_radius.py v0.1.2, tag HN40); graph/radius files are regenerated locally by RUN_HN17.cmd into text_lit/graph/ (sandbox copies not pushed; ranking recorded below).

## HN-R16  Venkatram, A., Snyder, M. G., Heist, D. K., Perry, S. G., Petersen, W. B., & Isakov, V. (2013). Re-formulation of plume spread for near-surface dispersion. *Atmospheric Environment, 77*, 846–855. https://doi.org/10.1016/j.atmosenv.2013.05.073
Seeds: low wind; meander; effective velocity; sigma_v; friction velocity; Monin-Obukhov length; stable conditions; plume spread. Graph: 10 pages, 82 candidates → 75 nodes, 520 PMI edges, 3 template cliques dropped. Lift ranking: low wind 4.25, effective velocity 4.07, meander 3.32, sigma_v 3.03, friction velocity = Monin-Obukhov length 2.71 (tied; they co-occur in every sentence, edge PMI 3.18 is the graph's strongest), stable conditions 2.00, plume spread 1.69. Radius 1.116 (median edge × 2): 9 phrases, 6 of 18 paragraphs cover 9/9; "wind speed" is the only non-seed inside the radius (dist 0.62).
Quotes within the radius (p. 847 unless marked):
(a) "Under low wind speeds, horizontal meandering of the wind spreads the plume over large azimuth angles, which might lead to concentrations upwind relative to the vector averaged wind direction." … "when the mean wind speed is close to zero, the horizontal plume spread covers 360 degrees."
(b) "U_e = (2 sigma_v^2 + U(z)^2)^(1/2) … the effective velocity is non-zero even when the mean velocity is zero. The minimum value of the effective velocity is sqrt(2) sigma_v." Weight of the random state f_r = 2 sigma_v^2 / U_e^2 → 1 as U → 0.
(c) "if the source height and the receptor height are close to zero, and the receptor is close to the line source, the ground-level concentration is insensitive to the choice of the height to evaluate the wind speed because the ground-level concentration is inversely proportional to the product sigma_z U, which is independent of U."
(d) p. 846/855: "the plume spreads as well as the wind speed used to estimate concentrations in a dispersion model form a set of coupled variables."
(e) p. 854: stable-case under-prediction "is substantially reduced if RLINE is run without the meander algorithm, which suggests that the treatment of wind meander might require modification."
What it changes for CEAR. (i) At low wind the sector mask (fromport_*, HN-M25) loses its physical content: with f_r → 1 the near receptor receives the local source from all azimuths, so the HN-M39 low-wind cell must not be sector-conditioned; the HN-M38 finding that decoupling concentrates at low wind (hu–wo 0.255) is the regime (a) predicts for the receptor nearest the counters. (ii) The dilution factor is U_e, not the 10-m speed: sigma_v is absent from hh_hourly_v2 (sknt, ws_ms only), so any "volume ÷ wind" dose is an approximation bounded below; ws_ms is floored at 0.5 m s⁻¹ and the dose is labelled as such. (iii) Quote (c) cautions against over-reading the dilution dose for a ground-level receptor beside a ground-level source: close in, C ∝ 1/(sigma_z U) with sigma_z ∝ u_* x / U, so C ∝ 1/(u_* x) and the wind-speed dependence cancels, leaving friction velocity; Hudson is hundreds of metres from the counters, so the dependence is partial — the reason both doses run side by side. (iv) Quote (e) is a known dispersion-model limit in stable low-wind conditions; the empirical contrast is its complement, not a dispersion-model claim.
Grade of use: method-shaping; no CEAR posterior is drawn from this source.


<!-- appended verbatim from READING_NOTES_v1_add_HN18.md -->

# READING_NOTES_v1_add_HN18.md — lane HN, CEAR v1.0.39, 2026-11-05 16:45 CST (17:45 ET)
Private speech. Remote head at intake a5c4dcf3 (HN-M40 empirical run published by TL). Source read through the staged Dropbox copy (connector text extraction, 9 pages); the graph/radius run on this source is deferred to a local pdf->txt pass (hh_pdf2txt.py) because the connector extraction strips inter-word spaces and would corrupt the phrase graph — recorded as a limit, not skipped silently.

## HN-R17  Snyder, M. G., Venkatram, A., Heist, D. K., Perry, S. G., Petersen, W. B., & Isakov, V. (2013). RLINE: A line source dispersion model for near-surface releases. *Atmospheric Environment, 77*, 748–756. https://doi.org/10.1016/j.atmosenv.2013.05.074
Passages (pp. 749–750, 752–754, de-spaced from the extraction, wording preserved):
(a) "for light wind, stable conditions, when u* is generally small, an adjustment is made to the friction velocity based on the work of Qian and Venkatram (2011)" — at Cardington, as wind speeds became small, u* "was much larger than values predicted by those from AERMET"; the adjusted u* then re-enters L and every dependent parameter "for internal consistency".
(b) "RLINE has a lower limit for the effective wind speed used in the dispersion calculations that is a function of the lateral turbulence … when the mean wind goes to zero, the horizontal wind energy will maintain at 2 sigma_v^2. Therefore, the minimum effective wind speed is set at sqrt(2) sigma_v." With sigma_v = sqrt(0.6 w*^2 + 1.9 u*^2) (Cimorelli et al. 2005) and U_e = sqrt(2 sigma_v^2 + U(zbar)^2).
(c) Meander weight f = 2 sigma_v^2 / U_e^2, "limited to be between 0 and 1"; the meander component spreads material "radially outward from the source equally in all directions".
(d) CALTRANS 99, winds below 1.5 m/s: "a slight degradation of this performance with a slight tendency to overpredict the concentrations particularly at 50 and 100 m downwind. Light winds are related to more extremes in stability (stable or unstable)."
(e) Upwind receptors (CALTRANS, Raleigh): over-prediction by about a factor of two and six-fold scatter; "the observations show no distinguishable trend in concentrations with distance from the highway"; "there appears to be a need to further examine the meander algorithm".
What it changes for CEAR. (i) sigma_v is computable from u* and w*, both of which hh_aermet_lite.py already estimates from the ASOS record; the v1.0 approximation max(ws_ms, 0.5) can be replaced by U_e = sqrt(2 sigma_v^2 + ws_ms^2) once an hourly ustar/wstar table exists — v1.1 accepts it through --met. (ii) Quote (a) is a caution for the stable low-wind cells: the 10-m speed understates dilution when u* is under-estimated, so the low-wind cell is the one where the dose approximation is worst; the ladder reports the control pair there for that reason. (iii) Quote (d) is HN-M38 (c) restated from the model side: low wind and stability extremes are entangled, so the contrast is read as a low-wind contrast, not a stability contrast. (iv) Quote (e) warns that at a receptor not downwind of the counters the distance-decay expectation can vanish under meander — the Hudson coupling statistic does not assume decay, only differential decoupling, which is why it was chosen over a concentration regression.
Grade of use: method-shaping; no CEAR posterior drawn from this source.


<!-- appended verbatim from READING_NOTES_v1_add_HN19.md -->

# READING_NOTES_v1_add_HN19.md — lane HN, CEAR v1.0.39, 2026-11-05 17:05 CST (18:05 ET)
Private speech. Code-as-source reading (directive: review all directories before coding): hh_linesource_weight.py v0.2.1 and hh_traffic_dose_test.py v0.2 at 26e45afd, each read in full, beside READING_NOTES DE/DG (Venkatram & Horst 2006; Schulte & Venkatram 2018 ch. 4).

## HN-R18  Schulte, N., & Venkatram, A. (2018). *Urban transportation and air pollution* (ch. 4, as implemented in hh_linesource_weight v0.2). Elsevier. — and the repo's own implementation record
What the existing implementation already supplies, which HN17/HN18 treated as missing: (i) σ_v is not absent — v0.2 joins KSAV 1-minute σ_θ from met/ksav_1min_hourly_v1.csv (n_valid ≥ 30) and sets σ_v = U·σ_θ, falling back to the 0.5 m s⁻¹ AERMOD floor only when the join is empty; the HN18 note's data request for 1-minute ASOS is therefore withdrawn as already satisfied, and the ‑‑met pathway in hh_lowwind_afternoon_v11.py should read this file rather than an AERMET table. (ii) The meander state f_r = 2σ_v²/U_e² with C_m = √(2/π) q θ_s / (2π U_e σ_z(x_p)) per segment (their Eqs. 4.9–4.13) is in w_total; HN-R16/R17's physics is thus already a column, not a proposal. (iii) Initial vertical spread from vehicle wakes h₀ = 4 m (Eq. 4.8), the RLINE parallel-wind limit beyond 75°, and the exact Venkatram–Horst integral at all angles are switchable against the v0.1.1 weight (new beside old, honoured there). (iv) The chapter's scope (pp. 82–83): primary emissions, a few km, transport and dispersion only; barriers act to ~50 H, so at 1–6 km they are excluded — consistent with receptor distances here.
What the dose test (v0.2) did with it: X_dose = Σ_r H_r w_{s,r}, anomalised by month×hour, OLS slopes with 3-day block bootstrap, wind-speed and class adjustment by residualisation, verdicts DOSE / TIMING-ONLY / NONE. That is a frequentist screen with a shared clock removed; it does not pool receptors, does not constrain the slope's sign, and reports intervals rather than posteriors — the gap HN-M46 fills.
Consequence: the unified model's design column is the v0.2 w_total file (regenerable by hh_linesource_weight.py --hourly hh_hourly_v2.csv); no new physics is introduced in HN19, only the inferential layer that the directives require (Bayesian, converged, graded).
Limit recorded: the phrase-graph run was not executed on this source this turn (code read in full instead); the chapter PDF is staged from Dropbox and queued for hh_pdf2txt + hh_reading_graph locally with seeds "meander; sigma_v; initial vertical spread; parallel wind; barrier".


<!-- appended verbatim from READING_NOTES_v1_add_HN20.md -->

# READING_NOTES_v1_add_HN20.md — lane HN, CEAR v1.0.39, 2026-11-05 17:10 CST (18:10 ET)
Private speech. Source read through the staged Dropbox copy (connector extraction, 13 pages; phrase graph deferred to local pdf2txt for the same de-spacing reason as HN-R17).

## HN-R19  Heist, D., Isakov, V., Perry, S., Snyder, M., Venkatram, A., Hood, C., Stocker, J., Carruthers, D., Arunachalam, S., & Owen, R. C. (2013). Estimating near-road pollutant dispersion: A model inter-comparison. *Transportation Research Part D, 25*, 93–105. https://doi.org/10.1016/j.trd.2013.09.003
Passages (wording preserved, de-spaced): (a) "Model performance measures are calculated using concentrations observed and estimated that are paired in time and space, since many of the health related questions involve outcomes associated with spatially and temporally distributed human activities" — and this pairing "creates much more of a demand on the accuracy of the models than typical regulatory evaluations". (b) Idaho Falls, all days: RLINE FB 0.23, NMSE 0.96, R 0.85, FAC2 0.73; AERMOD-V FB 0.38 / FAC2 0.59; CALINE4 NMSE 1.94. Caltrans 99 downwind: RLINE FB 0.05, NMSE 0.34, FAC2 0.78; ADMS NMSE 0.20, FAC2 0.85. "All of the models have positive fractional bias, indicating a tendency in the models to underestimate the observed concentrations." (c) "In all cases, performance is generally better for higher winds than for lighter winds" (Idaho Falls); at Caltrans the opposite for > 2 m s⁻¹. (d) "receptors upwind of the road measure on average approximately 10 % of the concentration measured at a corresponding distance downwind"; upwind FAC2 0.30 (RLINE), 0.25 (AERMOD-V), 0.12 (ADMS). (e) Best performance in near-neutral and weakly stable conditions; "most challenged" in stable (Idaho) and convective (Caltrans).
What it changes for CEAR. (i) The design column X_{s,t} of hh_physics_joint_v1 is itself a model output with a documented error distribution: paired-in-time FAC2 ≈ 0.75 means roughly a quarter of hourly kernel values are off by more than a factor of two, and the error is multiplicative and skewed, not additive — so the attenuation noted in HN-M46 (4) has a quantifiable scale: log-normal with σ_log ≈ 0.5 reproduces FAC2 ≈ 0.75. (ii) Light-wind hours carry the largest kernel error (c); these are exactly the hours the HN-M38/M40 programme targeted, which is a second, independent reason the stratified contrasts could not resolve. (iii) The 10 % upwind figure (d) is the empirical size of the meander term; w_total's meander share in the repo's summary (6–9 %) is consistent with it — a check that the v0.2 weight is in the right regime without any fitting. (iv) Systematic under-prediction (b) biases β upward if uncorrected, in the opposite direction to attenuation; neither is corrected in v1.0, both are stated.
Grade of use: method-shaping; no CEAR posterior drawn from this source.


<!-- appended verbatim from READING_NOTES_v1_add_HN21.md -->

# READING_NOTES_v1_add_HN21.md — lane HN, CEAR v1.0.39, 2026-11-05 18:50 CST (19:50 ET)
Private speech.

## HN-R20  Heist et al. (2013) §3, "Model comparison performance measures" — adopted as the comparison vocabulary for the joint model
Definitions quoted: FB = (C̄_o − C̄_p) / (0.5 (C̄_o + C̄_p)); NMSE = mean((C_o − C_p)²) / (C̄_o C̄_p); R = Pearson correlation of paired values; FAC2 = fraction with 0.5 ≤ C_p / C_o ≤ 2. "Observed and predicted concentrations are paired in time and space" because "the pollutant concentration at the time and location where a study participant is exposed is of importance"; this "creates much more of a demand on the accuracy of the models than typical regulatory evaluations of concentration distributions unpaired in time or space". Reference values for a well-performing line-source model, paired: FAC2 0.73–0.85, NMSE 0.2–1.0, FB 0.05–0.25 (positive = under-prediction).
Use in CEAR: M1's posterior predictive check will report FB, NMSE and FAC2 of the fitted mean against the observed excess, paired by hour and receptor, on the same footing as the dispersion literature — so the manuscript can state whether a Savannah receptor panel with an allocated heavy count behaves like the tracer studies (FAC2 ≈ 0.75) or worse, and by how much. These are descriptive diagnostics; the inferential statement remains β's posterior and its gates.
Limit: these are model-vs-tracer statistics; CEAR's y is an excess over a background, so FB can be dominated by background mis-specification — which is why the residual topology (HN-M47) runs beside them.


<!-- appended verbatim from READING_NOTES_v1_add_HN22.md -->

# READING_NOTES_v1_add_HN22.md — lane HN, CEAR v1.0.39, 2026-11-05 20:50 CST (21:50 ET)
Private speech. Source: the Dropbox text of Boybeyi (ed.) 2000, *Mesoscale Atmospheric Dispersion* (WIT Press), ch. 1 §5.1–5.2, read through the staged copy; phrase graph deferred to the local text_lit pass (the .txt is already plain text, so hh_reading_graph can run on it directly with seeds "sea breeze; land breeze; fumigation; meander; gravity wave").

## HN-R21  Boybeyi, Z. (Ed.). (2000). *Mesoscale atmospheric dispersion*. WIT Press. Ch. 1, §5.1.1 Sea and land breezes; §5.2.1 Gravity waves
Quotes: (a) "By mid afternoon, the sea breeze reaches its greatest development, and as the sun sinks by late afternoon it begins to weaken." (b) "Frequently, at night after a sea breeze has dissipated, a weak land breeze circulation forms … This is more likely to occur during the winter season … The land breeze is usually much weaker than the sea breeze." (c) "Sea and land breezes are important for mesoscale dispersion processes because of the associated changes in atmospheric stability, turbulence and transport patterns … Strong fumigation usually occurs at the sea breeze front, which can bring high concentrations down to ground level several tens of kilometers downwind of the source." (d) Gravity waves: "periodic variations in wind direction may cause plume meander" and "isolated patches of turbulence, even in the interior of stably stratified fluids".
What it changes for CEAR. (i) HN-M42 flagged the low-wind afternoon tertile as skewed late (19 h: 349 vs 15 h: 209). Quote (a) is the mesoscale reading: Savannah's 15–19 h window straddles the sea-breeze maximum and its decay, so "low wind" at 18–19 h is largely the collapse of the sea breeze, a regime change rather than a random draw of calm hours — wind tertiles within that window are not exchangeable across hours, which is the formal reason v1.1 of the ladder was told to rank wind within hour. (ii) In the joint model this enters as a decision about the log U term: a single site × log U slope assumes dilution has the same meaning at 15 h and 19 h; a site × log U × (sea-breeze phase) interaction is the v1.1 candidate if the residual ACF24 or the residual filtration shows an afternoon structure. (iii) Quote (c) warns that a sea-breeze front can deliver elevated concentrations tens of kilometres downwind — Tybee's isolation in the response topology (HN-M1, T39F) may be a sea-breeze-front effect rather than distance alone; this is a hypothesis for the Tybee reference discussion, not a finding. (iv) Quote (b): the winter land breeze is the regime in which nocturnal drainage from the port reaches the mainland receptors; it argues for keeping the win = pre26/post26 calendar split and month intercepts rather than pooling seasons.
Grade of use: interpretive; no CEAR posterior drawn from this source.


<!-- appended verbatim from READING_NOTES_v1_add_HN23.md -->

# READING_NOTES_v1_add_HN23.md — lane HN, CEAR v1.0.39, 2026-11-06 00:55 CST (01:55 ET)
Private speech.

## HN-R22  Heist et al. (2013) Tables 2–3 and §5.2, re-read against the first CEAR paired measures
Table 2 (Idaho Falls, all days, paired): RLINE FB 0.23, NMSE 0.96, R 0.85, FAC2 0.73; ADMS 0.36 / 1.14 / 0.88 / 0.70; AERMOD-V 0.38 / 1.26 / 0.84 / 0.59; CALINE4 0.42 / 1.94 / 0.76 / 0.59. Table 3 (Caltrans 99 downwind): RLINE FB 0.05, NMSE 0.34, R 0.75, FAC2 0.78; ADMS 0.09 / 0.20 / 0.78 / 0.85; CALINE3 0.25 / 2.26 / 0.29 / 0.45. §5.2: with monitors on both sides of the road, "receptors upwind of the road measure on average approximately 10 % of the concentration measured at a corresponding distance downwind"; upwind FAC2 falls to 0.30 (RLINE), 0.25 (AERMOD-V), 0.12 (ADMS).
What it changes for CEAR. The CEAR paired measures (HN-M60: FB 0.03, NMSE 58, R 0.22, FAC2 0.31) resemble the tracer studies' *upwind* statistics, not their downwind ones. That is the right comparison class: the three receptors are 1–6 km from the counted roads, far outside the 18–200 m downwind arrays where FAC2 0.7–0.85 is attained, and most hours are not downwind of either counter (X = 0 in 15.9 % of rows; meander-only weights in many more). The tracer literature therefore predicts roughly what we observe — a counted-road term with a small, noisy paired fit — and the manuscript can say so with citations rather than treating FAC2 0.31 as a model failure. The inferential object stays β (and its unconstrained posterior), not the hourly prediction.


<!-- appended verbatim from READING_NOTES_v1_add_HN24.md -->

# READING_NOTES_v1_add_HN24.md — lane HN, CEAR v1.0.39, 2026-11-06 08:35 CST (09:35 ET)
Private speech. Source read through the staged Dropbox copy (connector extraction, 40 pages incl. tables); phrase graph deferred to the local pdf2txt pass (de-spacing).

## HN-R23  Owen, R. C., Heist, D. K., Snyder, M. G., Miller, R., Kent, L., Buechlein, M., & Carr, E. (2025). Incorporation of RLINE into AERMOD: An update and evaluation for mobile source applications. *Journal of the Air & Waste Management Association, 75*(4), 304–321. https://doi.org/10.1080/10962247.2024.2447458
Passages (wording preserved, de-spaced): (a) "testing with real-world scenarios, where source-receptor distances are much greater than in the field studies used to develop and evaluate the R-LINE model, illustrated that RLINE concentrations deviated significantly from … VOLUME and AREA source types"; design concentrations "up to 45 % higher". (b) Table 1 refit by genetic algorithm against Idaho Falls (vertical) and Prairie Grass (lateral): a 0.57 → 0.7; b_s 3.0 → 1.5; b_u 1.5 → 1.0; c 1.6 → 1.4; d_s 2.5 → 1.5; d_u 1.0 → 2.5. (c) GM Sulfate: "All source types overpredict the measurements when the winds are < 1 m/s and the measured concentrations are low … more pronounced in stable atmospheric conditions and with the source types that account for meander"; "the wind was not blowing toward the monitors, which the model can only partly capture via meander parameterization". (d) Berkeley: on the lowest-wind, near-parallel day "the meander weighting is too high, either as a result of an underestimate of the wind speed or in the underlying meander weighting factor". (e) Meander fraction now follows AERMOD's distance-dependent function: "less than 15 % for distances less than 1000 m" increase over the original.
What it changes for CEAR. (i) Our receptors sit at 1–6 km — exactly the regime where (a) found the 2013 coefficients over-predict. The v0.2 weight uses Briggs urban sigmas rather than the RLINE curves, so the finding does not transfer coefficient-by-coefficient, but it says the kernel's level at these distances is uncertain by tens of per cent in a known direction (too high), which attenuates nothing in β but changes what β·X̄ means: if the kernel is high, the contribution estimate in HN-M64 is, if anything, an over-statement. (ii) (c)–(d) are the low-wind, stable, meander-dominated hours — the cells HN-M38/M40 targeted; the dispersion literature itself over-predicts there, so a low-wind Hudson signal attributed to counted roads would have been suspect on physical grounds even had the ladder found one. (iii) (e) gives a concrete v0.3 item for hh_linesource_weight: distance-dependent meander fraction. Grade of use: method-shaping; no CEAR posterior drawn from this source.


<!-- appended verbatim from READING_NOTES_v1_add_HN25.md -->

# READING_NOTES_v1_add_HN25.md — lane HN, CEAR v1.0.39, 2026-11-06 14:15 CST (15:15 ET)
Private speech. Source located through the web connector (Wiley and JSTOR records; abstract and conclusion text); the article PDF is not in literature/ — wish-list entry below.

## HN-R24  Geweke, J. (1993). Bayesian treatment of the independent Student-t linear model. *Journal of Applied Econometrics, 8*(S1), S19–S40. https://doi.org/10.1002/jae.3950080504
Record text: the method "exploits the equivalence of the Student-t distribution and an appropriate scale mixture of normals, and uses a Gibbs sampler to perform the computations"; "This article has set forth a method for practical, exact Bayesian inference in the independent Student-t linear model. The computations are based on the Gibbs sampler, applied to the mixture of normals" representation. Later work treats this sampler as the standard for the degrees-of-freedom problem and notes that ν itself is the hard parameter to estimate (data-augmentation reparameterisations, 2021).
What it changes for CEAR. hh_physics_joint_t_v1 is this construction with an AR(1) layer: the latent λ_{s,t} are the per-hour precision scales, their conditional is Gamma((ν+1)/2, (ν + η²/σ²)/2), and the regression block is the usual weighted conjugate normal once rows are whitened. The decision not to estimate ν follows the same literature's caution: with 36 site × month intercepts absorbing level, ν is weakly identified against σ and the λ's, so three fixed values bracket the answer instead. The posterior means of λ are themselves a diagnostic the Gaussian fit cannot give: which hours the model regards as outliers — the natural bridge to the smoke flag and to the episodic plumes the HN lane has been chasing.
Wish list (APA, for TL and Gemini): Geweke (1993) PDF for literature/; Fonseca, T. C. O., Ferreira, M. A. R., & Migon, H. S. (2008). Objective Bayesian analysis for the Student-t regression model. *Biometrika, 95*(2), 325–333 (reference prior for ν, if estimating ν becomes necessary).


<!-- appended verbatim from READING_NOTES_v1_add_HN26.md -->

# READING_NOTES_v1_add_HN26.md — lane HN, CEAR v1.0.39, 2026-11-08 17:00 CST (18:00 ET)
Private speech. Native run of hh_reading_graph.py v0.5.6 (seeded PageRank, lift ranking) and hh_reading_radius.py v0.1.2 on the Dropbox plain text "Tim L's audio-textbooks!/…/Mesoscale Atmospheric Dispersion (2000) Boybeyi, Z_.txt" (850 147 chars), page-marked at the running heads (293 pages). Command for local regeneration into text_lit/graph/:
`python hh_reading_graph.py "text_lit\repo\boybeyi2000_mesoscale.txt" --terms "urban heat island;mixing height;inversion;drainage wind;plume rise;coastal;convective boundary layer;Lagrangian time scale;plume width;ensemble average;shear;dispersion" --seed "sea breeze;land breeze;fumigation;meander;gravity wave;internal boundary layer;stable boundary layer;low wind" --tag HN26 --root text_lit --klocal 30` then `python hh_reading_radius.py "text_lit\repo\boybeyi2000_mesoscale.txt" --tag HN26 --seed "<same>" --root text_lit --cover 0.8 --maxpar 10`.

## HN-R25  Boybeyi, Z. (Ed.). (2000). *Mesoscale atmospheric dispersion* (Advances in Air Pollution 9). WIT Press. — graph and radius
Graph: 78 candidates → 74 nodes, 905 PMI edges, 49 grep-eligible; lifts fumigation 4.84, low wind 3.81, internal boundary layer 3.50, land breeze 3.07, sea breeze 2.82, stable boundary layer 2.76, gravity wave 2.05, meander 1.88; local candidates entering above 1.2: island circulation 1.59, surface roughness 1.35, wind speed 1.34. Strongest edges: sea breeze–land breeze 6.06; internal boundary layer–surface roughness 4.81; land breeze–island circulation 4.60. Radius 0.761: 12 phrases, 9 of 4 970 paragraphs cover 10/12.
Quotes inside the radius: (a) p. 14 — "Strong fumigation usually occurs at the sea breeze front, which can bring high concentrations down to ground level several tens of kilometers downwind of the source." (b) p. 14 — "their almost daily occurrence at many seaside locations during the warmer seasons results in significant differences in diffusion climatology over rather short distances." (c) p. 18 — gravity waves: "periodic variations in wind direction may cause plume meander … isolated patches of turbulence, even in the interior of stably stratified fluids." (d) p. 127 — "the PBL flow encounters sudden or gradual changes in surface roughness, temperature, wetness or elevation … land-sea breezes, urban heat islands … are likely to have nonhomogeneous boundary layers in them."
What it changes for CEAR. (i) Quote (b) is the formal warrant for the site × month intercepts and for not pooling seasons: the diffusion climatology differs "over rather short distances" and by season at a seaside site — Savannah's receptors are 1–6 km apart along a coast. (ii) Quote (d) with the internal-boundary-layer–roughness edge: the port–river–residential transition at Hudson is a roughness and temperature discontinuity, so an internal boundary layer forms there under onshore flow; the v0.2 dilution weight assumes a homogeneous surface layer and cannot represent it — a stated limit of X, and a second mechanism (beside the sea-breeze phase) for a Hudson-specific afternoon regime. (iii) Quote (c): meander by gravity waves is a stable-layer, mesoscale phenomenon — the night and the 20–23 h band, which showed the lowest kurtosis in HN-M73 (23–50), not the afternoon; it does not explain the afternoon result. (iv) Quote (a) is retained as the Tybee hypothesis (HN-R21 iii).
Grade of use: interpretive and design-shaping; no CEAR posterior drawn from this source.


<!-- appended verbatim from READING_NOTES_v1_add_HN27.md -->

# READING_NOTES_v1_add_HN27.md — lane HN, CEAR v1.0.39, 2026-11-08 17:15 CST (18:15 ET)
Private speech. Repository-as-source reading (the directive's "review all directories before you code", applied retrospectively to the history I had not read): 76 commit messages 30 Oct–5 Nov; hh_preliminary_analysis.tex (attached, v7.100 lineage) searched for the distributional checks.

## HN-R26  The manuscript already knew the tails were heavy
hh_preliminary_analysis.tex, Models section, "Distributional assumption check": the fitted residual series report excess kurtosis in [9, 131] with the Gaussian a-parameter check beside it; v7.59 (2026-10-10) records a hierarchical Student-t re-fit of the traffic bridge (hh_traffic_bridge_bayes.py) with ν = 2.24 and a shared emission factor e = 0.41 (0.34, 0.49) g km⁻¹, and notes that "the X–y relation is concave (y ∝ log10 X)", so a linear e is a scale-dependent summary. Two consequences the HN lane should have taken from its own manuscript before HN-M46: (i) the Gaussian joint model was contradicted by a check already printed in the document it was meant to extend; (ii) the concavity finding anticipates HN-M74's log1p(X)/rank(X) sensitivities — a log dose is the manuscript's own prior candidate. The joint model's novelty is the single physically computed dilution column pooled across receptors with AR(1) errors and convergence gates, not the heavy-tail treatment, and the panel must say so and cite v7.59.
APA for the lane sources already in literature/ (no new acquisitions): Zhao, Q., Zhang, L., & Cichocki, A. (2015). Bayesian CP factorization of incomplete tensors with automatic rank determination. *IEEE TPAMI, 37*(9), 1751–1763. Rubin, D. B. (1981). The Bayesian bootstrap. *Annals of Statistics, 9*(1), 130–134. Ballester, R., Casacuberta, C., & Escalera, S. (2026). *Topological data analysis for neural networks*. Dryden, I. L., & Mardia, K. V. (2016). *Statistical shape analysis: With applications in R* (2nd ed.). Wiley. Maroulas, V., Nasrin, F., & Oballe, C. (2020). A Bayesian framework for persistent homology. *SIAM J. Math. Data Sci., 2*(1), 48–74. Lu, Y. (2023). Assessing air pollution exposure misclassification using high-resolution PM2.5 concentration model and human mobility data. *Air Quality, Atmosphere & Health, 16*, 2225–2238.


<!-- appended verbatim from READING_NOTES_v1_add_HN28.md -->

# READING_NOTES_v1_add_HN28.md — lane HN, CEAR v1.0.39, 2026-11-08 17:40 CST (18:40 ET)
Private speech. Second native hh_reading_graph.py v0.5.6 + hh_reading_radius.py v0.1.2 run on the Dropbox plain text of Boybeyi (2000), page-marked at the running heads (293 pages), with boundary-layer seeds. Regeneration command (local, into text_lit/graph/):
`python hh_reading_graph.py "text_lit\repo\boybeyi2000_mesoscale.txt" --terms "internal boundary layer;surface roughness;convective boundary layer;Monin-Obukhov;similarity theory;turbulent kinetic energy;eddy diffusivity;inversion;decoupling;intermittent turbulence;gravity wave;dust dome" --seed "nocturnal boundary layer;low-level jet;stable boundary layer;mixing height;friction velocity;Obukhov length;surface heat flux;heavy-tailed" --tag HN28 --root text_lit --klocal 30` then `python hh_reading_radius.py ... --tag HN28 --seed "<same>" --root text_lit --cover 0.8 --maxpar 10`.

## HN-R27  Boybeyi, Z. (Ed.). (2000). *Mesoscale atmospheric dispersion* (Advances in Air Pollution 9). WIT Press. — ch. 2 (averaging), ch. 3 (shear and the nocturnal jet), ch. 4 (PBL parameterisation)
Graph: lifts mixing height 5.72, low-level jet 5.69, nocturnal boundary layer 4.04, stable boundary layer 3.09, surface heat flux 2.84, Obukhov length 2.66, friction velocity 2.31; strongest edges surface heat flux–surface heat 6.24, friction velocity–Obukhov length 5.47, nocturnal boundary layer–stable boundary layer 4.85, internal boundary layer–surface roughness 4.81. The seed "heavy-tailed" does not occur in the book (R6 report) — the heavy-tail question is a statistics question the dispersion text does not pose; recorded, not substituted. Radius 0.716: 10 phrases, 4 paragraphs cover 8/10.
Quotes (all four radius paragraphs are in met/HN_reading_HN28/…_radius_v1.md verbatim): (a) p. 56 — a 30-minute average samples three large-eddy turnover times in a CBL "but would still be considerably shorter than the significant variations over one diurnal period"; "micrometeorologists often reject data obtained during periods when the mean wind had 'shifted' midway through the observing period". (b) p. 84 — the nocturnal LLJ "will also play an important role in MAD through Pasquill's delayed mixing mechanism". (c) p. 84 — "the formation of a nocturnal surface inversion … decouples the nocturnal boundary layer from the remainder of the well-mixed daytime PBL above … The residual layer then begins to sweep through an inertial oscillation, resulting in the formation of a nocturnal low-level jet." (d) p. 146 — z/L "forms the dimensionless similarity parameter of the M-O similarity theory … a measure of buoyancy or stability effects in the surface layer".
What it changes for CEAR. (i) (c) gives the night-time counterpart of the afternoon regime: a decoupled surface layer under the residual layer, with shear that "may distort a pollutant cloud" — the second contrast specified in HN-M82. (ii) (a) is the warrant for not going below the hour and for 168-h blocks: the hourly panel is itself an average across turnover times, and the "shifted mean wind" caveat is exactly the sea-breeze onset hour problem of HN-M42. (iii) (d) with the friction velocity–Obukhov length edge: the v0.2 weight uses Pasquill class as a proxy for z/L; a direct z/L from hh_aermet_lite (u_*, L) is the replacement to test in the weight (v0.3 item, beside the distance-dependent meander fraction of HN-R23).
Grade of use: method-shaping; no CEAR posterior drawn from this source.


<!-- appended verbatim from READING_NOTES_v1_add_HN29.md -->

# READING_NOTES_v1_add_HN29.md — lane HN, CEAR v1.0.39, 2026-11-08 21:55 CST (22:55 ET)
Private speech. Seeded PageRank/lift and radius rerun natively with hh_reading_graph.py v0.5.6 and hh_reading_radius.py v0.1.2 on the available Dropbox plain text of Boybeyi (2000), page-marked at running heads (293 marked pages). Seeds: nocturnal boundary layer; low-level jet; stable boundary layer; mixing height; friction velocity; Obukhov length; surface heat flux. Graph: 77 candidates, 74 nodes, 1 040 PMI edges, 51 grep-eligible; strongest lifted seeds mixing height 5.72, low-level jet 5.69, nocturnal boundary layer 4.04, stable boundary layer 3.09, surface heat flux 2.84, Obukhov length 2.66, friction velocity 2.31. `heavy-tailed` was absent from this meteorology book; it was not forced into the graph. Radius 0.716, ten phrases, four paragraphs covering eight of ten.

## HN-R28  Boybeyi (2000), chapters on boundary-layer averaging and nocturnal transport
Radius passages (p. 56): 30 minutes can sample three large-eddy turnover times yet remain shorter than a diurnal period; even three or four hours may not produce a stable sample, and the "mean wind" depends on larger-scale eddies. (p. 84): the nocturnal low-level jet affects mesoscale pollutant transport; a surface inversion decouples the nocturnal boundary layer from the daytime residual layer, and inertial-oscillation shear may distort the pollutant cloud. (p. 146): z/L is the surface-layer similarity parameter for buoyancy/stability.
Method consequence: the t model's AR transitions across retained rows require actual elapsed-time treatment, not row adjacency (HN-M83); the nocturnal band may have a distinct transport geometry. The six-band residual filtration must test night and afternoon separately, but its interpretation remains exploratory and subject to T39F support boundaries.

## HN-R29 — West–Harrison, missing observations and the clock (HN31)

2026-11-08 22:16 CST / 23:16 ET. Status: read → native analytics → TeX/figure update. The main note files were not being appended: HN1–HN30 side-file entries are now consolidated above, verbatim and in numeric order (6707fdaa); originals retained as provenance.

**Graph → radius → whole paragraphs.** `hh_reading_graph` run HN31, source `text_lit/repo/Bayesian Forecasting and Dynamic Models (1997) Mike West, Jeff Harrison.txt`; seeds `missing observation;irregular timing;evolution variance;autoregressive;missing data;observation variance;outlier`. The seeded PageRank selects relevant phrase nodes; the radius is a shortest-path distance on edge lengths 1/PMI, not a page-number window. HN31 radius 0.704 covers 8 phrases, 4 of 4,153 paragraphs, with 7/8 seed coverage. All graph nodes/edges and radius paragraph outputs are retained under `met/HN_reading_HN31/`. The radius output found §10.5.3 but its §10.5.2 paragraph is damaged by the repo text's OCR, and its fourth hit is a subject index (not substantive reading). The whole §10.5.2 paragraph was therefore read from the parallel Dropbox mirror text, `dbx_mirror/COMP/data science/research/CS8903_CEAR/literature/Bayesian Forecasting and Dynamic Models (1997) Mike West, Jeff Harrison.pdf.txt`, PDF p.366 / printed p.352; both versions remain in the repo. Source: https://doi.org/10.1007/b98971 .

**Whole paragraph, §10.5.2, printed p.352 (line breaks/hyphenation joined, no clause omitted).**

> Another problem of practical importance is the irregular timing of observations. So far we have assumed, as with all classical models, that the observations are equally spaced in time, and that the timing is precise. There will often be timing errors, some random, some systematic, that will be impossible to identify and quantify. Such minor discrepancies are assumed to be accounted for by the error sequences νt and ωt in the model. Of greater significance is the problem of observations arriving at intervals of irregular length. For example, monthly data may be recorded on a particular day towards the end of each month, but the precise day can vary between months. Daily observations may be recorded only to the nearest hour. In these cases, where the data are reported at an aggregate level but may be based on different numbers of time intervals at a lower level of aggregation, it is clear that the timing should, if possible, be accounted for in the model. If the timing is unknown then little can be done. Otherwise, the approach is simple. The answer lies in the fact that there is a basic, original time unit that provides a precise time scale. In the first example above the unit is the day, in the second it is the hour. If we define our model so that the observations are indexed by this basic unit, then the observations are equally spaced, but some, often many of them, are missing. Thus, with monthly data in the first example, if t indexes days and t = 1 represents January 1st, then we may receive data, Y29, Y57, Y86, . . . , one in each month, the others, Y1, Y2, . . . , Y28, Y30, . . . , being viewed as missing. Note that if the data are aggregates, the Yt above, for example, purporting to be monthly totals or averages of daily data, then further, obvious modifications are necessary to provide an appropriate model at the daily level.

**Whole paragraph, §10.5.3, printed p.352.**

> Some comments are in order concerning the use of discount models with missing data. The inherent, one-step ahead nature of the discount technique and the overly rapid decay of information if it is used to project step ahead, have been discussed in Sections 6.3 and 10.2.4. This feature is apparent when missing values occur. When θt evolves with no incoming data, whether truly missing or due to irregular timing, the evolution error variance matrix should be based on that most recently defined using the standard discount factors. For example, suppose that we evolve at t = 4 as usual with W4 determined by discount factors. If Y4 and Y5, say, are missing, then the evolution over the corresponding time intervals is based on W5 = W6 = W4, that value most recently used in a time interval when an observation was made. Only when the next observation Y7 arrives is the discount technique applied again, determining W8 for evolution to t = 8.

**Whole exercise, printed p.62 / PDF p.76, Ex.6.**

> (6) Suppose that Yt is a missing observation, so that Dt = Dt−1. Given (μt−1|Dt−1) ∼ N[mt−1, Ct−1], obtain the distributions of (μt|Dt) and (Yt+1|Dt). Do this for the constant DLM {1, 1, 100, 4} when (μt−1|Dt−1) ∼ N[200, 40].

**Warrant → change.** Missing means no update, not no elapsed time. `hh_physics_joint_t_v2.py` now uses the elapsed-hour Δ in the AR(1) transition. The Gaussian Δ-step law is exact; the Student-t law for Δ>1 uses one scale on the aggregated innovation, explicitly approximate. §10.5.3 concerns discount models; v2 does not use discount factors and does not claim that paragraph establishes its t-gap approximation. The reading specifies the hourly clock, not the scale-mixture closure. Native fixture and real-data results: HN-M90–HN-M94 below; TeX §8.5.2 / Fig.24.

Receipts: *Tempus non saltat* (missing hours still elapse); *absentia non est zero* (missing exposure is not zero); *mutatis mutandis* (Gaussian gap law is not t-gap closure).


## REDO20261109B - Boybeyi source correction
Boybeyi, Z. (Ed.). (2000). Mesoscale atmospheric dispersion. WIT Press. PDF p.56, retrieved from the HN28 radius output, discusses nonstationarity and cases where even three or four hours do not give a stable sample. It does not justify a universal hourly floor or 168-hour bootstrap blocks. This amends HN-R27(ii); averaging and resampling need separate empirical justification. Graph/radius outputs and source hashes accompany this append. Full-note parsing is navigation, not revalidation of every historical inference. HN-R26 already records heavy tails and concavity. No new literature acquisition claimed.


## UNIFIED_SUPPORT20261109 — observation operators and irregular time
Stull, R. (2015). Practical meteorology: An algebra-based survey of atmospheric science. University of British Columbia. Printed p.767 defines the operator from an analysis variable to a secondary observed variable, replaces separate variances with covariance matrices, and describes off-time observations. Szunyogh, I. (2014). Applicable atmospheric dynamics: Techniques for the exploration of atmospheric dynamics. Printed p.406, equation 4.6, defines an observation function on the trajectory within an observation window and warns against assigning a boundary observation to two windows. Primary excerpts examined from the project shelf; formulas were checked against the textual descriptions rather than trusting damaged OCR symbols.
The native seedguard graph and radius run used a normalized Stull excerpt with seeds operator, observation, time: radius 6.952, three selected paragraphs. This supports source-specific measurement mappings, not an assumption that all sources are conditionally independent. It does not fit a joint CEAR posterior.


## XETEXFIX1 - engine-specific review build
Microtype documentation: font expansion is unavailable in XeTeX; tracking takes a boolean or font-set name, not the amount 50. The review candidate disables expansion, automatic tracking, extra kerning and interword spacing while retaining protrusion. The original failed build is preserved. Two candidate passes completed; warnings are mapped to source context, not presumed resolved. Visual QA and canonical promotion remain outstanding. See met/UNIFIED_SUPPORT20261109_XETEXFIX1.


## FIG24_STYLE20261109 - figure correction
Inspected the exact 83-page review PDF, page 72, fig:hn31beta. The original standalone figure failed hh_style: off-page text, glyph overlap, sans font and off-palette text. Regenerated the same four stored coefficient summaries with hh_style palette and serif fonts, a short noun-phrase title, labels and mathematical interval key. No full sentences in the replacement graphic or caption. The new standalone figure passed all style gates. Caption and figure bounds changed; no coefficients or new inference. Two review compiles completed; full-document visual QA and canonical promotion remain pending.


## TIME_CONTRACT20261109 - upstream temporal construction
The audit of hh_diurnal_align.py identifies row-based lagging after filtering, partial FHWA-class sums, and ambiguous/nonexistent clock-hour deletion. These are upstream construction issues, distinct from the HN residual sampler. lag_support.csv measures wrong elapsed pairs on the actual retained panel; allocation_days.csv reports class completeness, civil-day lengths and conservation discrepancies. No clock convention is invented, no alternative allocation is treated as observed, no posterior is regraded. Prior notes already require calibration of allocated hourly heavy traffic using hourly-classified stations. Next: source-clock verification and matched-support refits, not another unsupported positive-effect claim.

Triantafyllopoulos, K. (2021). Bayesian inference of state space models: Kalman filtering and beyond. Springer. Examined printed pp.63-64 and 72 (PDF pp.76-77 and 85): the indexing discussion states an equal-spacing assumption, while the model distinguishes observation and state-transition equations. This does not justify row shifting after deleting observations. The native source graph used a short normalized transcription; it produced no positive-PMI edges, so it supplies no expanded keyword neighborhood.


## CLOCK_COMPARE20261109 - source and reference model
Triantafyllopoulos, K. (2021). Bayesian inference of state space models: Kalman filtering and beyond. Springer. Chapter 4 opening, printed p.111 (PDF p.123), distinguishes specification of design, transition and covariance components. Source graph/radius ran on a normalized excerpt; not a full-book claim. Fixed-phi inference conditions on the specified covariance; it is not a fit of all model components.


## CLOCK_SOURCE20261109 - source and reference model
Triantafyllopoulos, K. (2021). Bayesian inference of state space models: Kalman filtering and beyond. Springer. Chapter 4 opening, printed p.111 (PDF p.123), distinguishes specification of design, transition and covariance components. Source graph/radius ran on a normalized excerpt; not a full-book claim. Fixed-phi inference conditions on the specified covariance; it is not a fit of all model components.

Source-domain amendment informed by METHOD_NOTES HM70: equality and support restrictions are distinct diagnostic objects. No new whole-book reading claim.


## CLOCK_SOURCE_RESULTS20261109 - covariance and support
Re-examined Triantafyllopoulos (2021), Bayesian inference of state space models, section4.1.2 (printed p.122, PDF p.134): the variance-sum result for component forecasts uses independence. This is not permission to subtract marginal credible-interval endpoints or independently pair draws from two alternative fits to the same data. The published CEAR means permit a deterministic sensitivity decomposition; a posterior distribution for that decomposition was not constructed.


## BASELINE_SUPPORT_SYNTHESIS_20261109 — direct reading
West, M. & Harrison, J. (1997), Bayesian Forecasting and Dynamic Models, second edition, sections10.5.1–10.5.3, printed351–352/PDF365–366, and10.6.1 printed353/PDF367 read directly. Missing observations skip the observation update, retaining prior mean/covariance after evolution. Irregular records remain on the basic physical clock; duration aggregates require observation-model modifications. Discount models hold the most recently established evolution-error covariance during the missing-data projection rather than repeatedly applying discount inflation. This prescription is specific to that discount construction, not a universal rule fixing physical process variance. Transformations can obscure component interpretation.
Sahu, S.K. (2022), Bayesian Modeling of Spatio-Temporal Data with R, section4.15.3, printed101–102/PDF124–125: null/alternative model priors and marginal likelihoods are required for Bayes factors; coefficient sign probability is not posterior probability of a point null. Section8.2 printed239–242/PDF262–265: aggregate each joint daily spatial posterior draw before reporting annual predictions and uncertainty. The printed example changes its stated reference category between explanatory text and table discussion; no reference-category claim is transferred to CEAR. Its random observation validation split is not adopted as CEAR's protected temporal validation.
Repository figure programme v4 read; lightness encodes weights of one object, grey comparators, role colors consistent across figures; hh_style apply/audit required. Repository topological directive read in full; it explicitly says it is not a reconstruction of SKILL.md.


## COHERENCE_REVIEW_20261109 — readings and implemented consequences
Primary reading: Stan Development Team, Stan User's Guide, Posterior and Prior Predictive Checks, src/stan-users-guide/posterior-predictive-checks.qmd, Git blob 5b218b54d5816366bf9e7a375141b2960b70dba3. Read the returned chapter, including posterior predictive integral, discrepancy statistics, nonuniform calibration warning, prior predictive checks and mixed replication. Consequence: use the same design/mask/statistic for observed and replicated response checks; do not label a predictive tail probability Pr(H0|Y). The displayed mixed-model notation in the source is not transferred; the explicit joint-density factorization is the unambiguous formulation.
Repository review: literature/joint_repair_literature_review.txt, blob 6d53624169cf7bef047255ca9228cc7db37f2ac6, read fully as a secondary authored review, not primary-paper reading. It requires paired covariance/scale draws and names development validation reuse. Consequence: tensor_response_operators.py aggregates joint draws, tests common-reference cancellation and preserves masks.
Repository source: hh_tensor_topology_v1.py blob 5fe3a4702eeca9f9ed3696f3ee1866a9eeae143e inspected. Variance terms in fbcp are first order; exact independent-mode moment calculation includes higher-order covariance products. Conditional draw operators and component tests were executed, not a new CEAR fit.
Requested Zhao et al. paper was located in literature/ but GitHub returned a too-large response and a download link, not text. No new direct reading of that primary PDF is claimed. Project-file search did not retrieve the pinned Fall SKILL.md; no verbatim D0–D13 recitation claimed. EBSCOhost was not available in connector discovery.


## ESS10_SUPPORT_20261110 — primary reading and graph workflow
Murray, I., Adams, R. P., & MacKay, D. J. C. (2010). Elliptical slice sampling. In Y. W. Teh & M. Titterington (Eds.), Proceedings of the Thirteenth International Conference on Artificial Intelligence and Statistics (Vol. 9, pp. 541–548). PMLR. https://proceedings.mlr.press/v9/murray10a.html
Read all eight supplied PDF pages. Figure2/printed543 defines the full ellipse and randomized bracket; section2.3 proves prior invariance/reversibility; section2.4/545 rules out deterministic endpoints; section2.5 explains conditioning and offset limits; section3.3/546 requires a conditional Gaussian prior for blocked updates. The paper's experiments fix covariance and likelihood hyperparameters; this is not evidence that hyperparameter mixing is automatically adequate in CEAR.
Local PDF extraction used pypdf with explicit page markers. The approved CloudConvert call failed because that connector was not selected on the approval reply; no CloudConvert conversion is claimed.
Retrieved hh_reading_graph.py blob3abbb86e5686f40af465ea46779cd5137f4479bd and hh_reading_radius.py blobd790e30c1a22968a7d16c5792cfdd4dc1df0ba00. Executed an extracted-core native analysis of positive-PMI PageRank, twin handling and inverse-PMI Dijkstra distances; this was NOT full CLI execution of the repository scripts. Seeds taken from the primary paper: gaussian prior; conditional prior; reversibility; bracket. Eight-page-paper setting maxdf0.75, minlift1.2, inverse-PMI median radius factor2. Lift: reversibility17.2857 (isolated seed; not corroboration), conditional prior5.4522, bracket4.9419, gaussian prior3.1828; proposal2.3395. The graph is a navigation aid, not a measure of methodological truth. Full pages remained relevant for this short paper. The installation workflow runs both actual repository CLIs and records their outputs separately; their paragraph-radius selection is not represented by the native whole-page inspection.
Stan reference141 is the documentation chapter at https://mc-stan.org/docs/stan-users-guide/posterior-predictive-checks.html. Git blob5b218b54d5816366bf9e7a375141b2960b70dba3 identifies source contents, not a scientific paper. Bibliography now cites the chapter URL; provenance remains here. No claim to have used Stan software is added by citing its documentation.

Actual repository CLI runs completed in this installation; logs in tex_staged/ESS10_SUPPORT_20261110_run_*.txt.


## EMPIRICAL_TENSOR_RECONCILIATION_20261110
Correct the existing Murray2010 ESS reference rather than add a second citation: Murray, I., Adams, R. P., & MacKay, D. J. C. (2010). Elliptical slice sampling. In Y. W. Teh & M. Titterington (Eds.), Proceedings of the Thirteenth International Conference on Artificial Intelligence and Statistics (Vol.9,pp.541–548). PMLR. https://proceedings.mlr.press/v9/murray10a.html . Existing key murray2010slice retained; murray2010ess citations redirected. No new primary-paper reading or graph-CLI execution claimed in this reconciliation. Source-specific reading consists of the empirical axes, fit, residual diagnostics and traffic-conditioned output retrieved from the repository. These supersede my implication that only a proposed tensor existed.


## SECTION10_20261110 — reading and conclusions
Stan Development Team. (n.d.). Problematic posteriors. In Stan User's Guide. https://mc-stan.org/docs/stan-users-guide/problematic-posteriors.html
Inspected the bounded GitHub source response, blob419c94b985bb0c8078aa05cf0fd9d820b0617399: collinearity, prior regularization, invariant mixture predictions, and sampling difficulties. Do not claim the truncated remainder was examined. The reliable conceptual distinction is between proper posterior computation, likelihood identification and invariant predictive functionals. The displayed IRT/general-collinearity transformations contain algebraic problems; they are NOT transcribed into CEAR. Instead the manuscript uses its own exact relation Av=0 and constancy of g(q) on observation-equivalence classes. Proper priors can regularize a decomposition without adding likelihood information about that split.
The three-block supplied text is a selected excerpt with normalized wrapping and transcribed parameter names, not a complete chapter or PDF pagination. Seeds prior;identifiability;posterior;inference support a targeted repository hh_reading_graph.py and hh_reading_radius.py run in the installer. No new native full-script PageRank execution is claimed before that local run. This reading changes the limitations panel and constrains Section10; it does not change empirical grades.
Full Fall SKILL.md was not recovered: project retrieval returned unrelated hydrology source, and Dropbox search did not stage the requested Python tools. No claim of complete three-root or literature-corpus inspection.

Actual repository graph/radius CLI runs completed at installation; output logs: tex_staged/SECTION10_20261110_run_*.txt.


## ABSTRACT_20261110 — evidence audit
Inspected current published dba48bb7, guide, S1–S13 table, two-year model table, historical HAC table, temporal-control sensitivity, SO2 changepoint table and source hh_so2_cp_two_sites.py blob223b4face66224faba262555524798693fa39f8c. This is a source-code and manuscript audit, not a newly completed primary-paper review. The Gaussian segment evidence integrates an improper reference prior independently in each segment; its arbitrary multiplicative constant appears once under no break and twice under a break. Conditional date weights within a fixed segment count may cancel that constant, but a break-versus-none BF does not. The table's legacy scores therefore cannot justify an abstract-level evidence grade without a proper-prior or separately justified objective-BF construction. The beta-binomial branch uses proper Beta(0.5,0.5) priors and is a different case; temporal dependence and offset sensitivity remain separate questions.
S1 supplies nine positive descriptive TEMPO column contrasts, not nine independent posterior tests. S9's older Pr>=.98 statement is not transferable to the two-year or year-month specifications. Source documentation and code must outrank an inherited supported label when choosing abstract claims.

## NR20261110: near-road benchmark and normalization

Karner, Eisinger and Niemeier (2010), Environmental Science & Technology 44(14), 5334-5344, doi:10.1021/es100008x: all eleven PDF pages were converted to text; graph and radius used the full text, with direct examination of pp.5339-5342. Page 5340 and Table 4 report test disagreement for edge-normalized PM2.5; pp.5340-5342 explain background and averaging-period effects. The abstract alone does not justify a universal no-gradient premise. Native graph: 54 nodes, 588 edges, all exported; radius 2.266; six selected paragraphs; phrase coverage is not comprehension coverage.

Owen et al. (2025), Journal of the Air & Waste Management Association 75(4), 304-321, doi:10.1080/10962247.2024.2447458, sections 2-3 examined through PMC. Idaho Falls contributed to dispersion-curve development, so fitting it is a development benchmark, not independent validation. Caltrans 99 uses 30-minute tracer observations; Idaho Falls uses 15-minute averages. The EPA dataset DOI 10.23719/1531138 has no downloadable distribution and gives access routes; do not treat its public metadata flag as staged numerical data. No new paper requested: the existing Owen citation is retained and its issue/pages completed.

## HARAMBEE_PRECEDENT_20261117 -- the five PDFs Kait located (Clark Digital Commons, Harambee House, Inc. MTA Fund Collection; Soc. Sci. 12(6):358)
Source text: TL's OCR PDFs, extracted per PDF page (page numbers below are PDF page indices; the Clark cover sheet is p.1). Quotations are OCR text; the
Report Summary quotations agree across two independent OCR passes, the Final Report quotations rest on one pass and carry OCR damage. Check each against the scan before print.
Reading method: a native recomputation of the seeded PageRank lift and the PMI edge-length radius on fixed-length paragraph blocks, NOT a run of
hh_reading_graph.py or hh_reading_radius.py; the canonical CLI run on page-marked text is still to be made and its stdout filed.
Dates. Clark's "2023" is the posting year. The three Analysis documents are undated drafts; internal evidence: the latest reviewed document is the
August 2000 Record of Decision; Final Report PDF p.64 reads "The creation of EO 12898 eight years ago" (1994 + 8); the Executive Summary PDF pp.95-96
reproduce reviewer e-mails stamped 2002 and 2003. Cited as n.d. [about 2002]. The bioremediation review is dated September 2005 on its title page.
APA.
McClain, M. (n.d.). Report summary: Analysis of environmental justice: A scientific and technical review of the final environmental impact statement
  processes [Draft report, ca. 2002]. Citizens for Environmental Justice, Harambee House, Inc. Clark Digital Commons (posted 2023). https://commons.clarku.edu/harambee/
McClain, M. (n.d.). Executive summary: Analysis of environmental justice [Draft report, ca. 2002]. Same publisher and collection.
Ashby, M. M. (n.d.). Final report: Analysis of environmental justice [Draft report, ca. 2002]. Same publisher and collection.
McClain, M. (2005, September). A scientific and technical review of the use of bioremediation as a clean up technique at the Savannah River Site.
  Citizens for Environmental Justice, Harambee House, Inc. Clark Digital Commons.
Boston, P. Q., Strouble, B., Balogun, A., Lugo-Martinez, B., McClain, M., Mitchell, M. M., Wasserman, K., Rahn, D., Greenberg, M., & Garibay, C. (2023).
  Community voices on the experiences of community-based participatory research in the environmental justice movement. Social Sciences, 12(6), 358.
  https://doi.org/10.3390/socsci12060358
Item URLs for the four Clark documents were not retrieved; the collection URL is given.
Report Summary (27 PDF pages; seeds environmental justice; disproportionately high and adverse; public participation; unit of analysis; cumulative).
  106 blocks, 23 phrases, 93 PMI edges; lift unit of analysis 1.76, environmental justice 1.42, cumulative 1.40; top edge unit of analysis--census tract 3.05; radius 3.134.
  Q1 p.8 (printed 6): "There is practically no effective or adequate environmental justice analysis included in the two primary EIS processes ... Therefore,
     the conclusions reached on environmental justice issues are not well justified."
  Q2 p.13: "The selection of a unit of analysis is critical, different analytical units generally result in different findings."
  Q3 p.12: two EISs on one census database reach different low-income characterisations: "Both sets of data are correct."
  Q4 p.9: "the distribution of stakeholders actively participating in the process does not appear to reflect the demographics of the impacted community."
  Q5 p.24 (printed 22): "People must be empowered with the tools, skills and information that will facilitate their significant and substantive" involvement.
Final Report (72 pages; same seeds). 395 blocks, 22 phrases, 112 edges; lift cumulative 1.65, environmental justice 1.57; radius 3.136.
  Q6 p.64: residents felt DOE was operating on "first Decide, then Announce" and then defend [OCR-damaged]; "We cannot be separated from the" environment [OCR-damaged].
Executive Summary (111 pages, 12 without text). 465 blocks; lift cumulative 1.57; top edge trust--not well justified 4.35; radius 2.489. pp.95-96 reviewer e-mails.
Community Voices (14 pages; seeds community-led; power; funding; ownership; trust). 165 blocks, 18 phrases, 56 edges; lift funding 1.86, power 1.46; edge savannah--harambee 2.80; radius 3.757.
  Panelist 4 is identified on p.11 as "with the Harambee House/Citizens for Environmental Justice"; the article does not name the panelist.
  Q7 p.8: "We still speak for ourselves, and we don't need academic institutions or the government coming in and telling us where our problems are or how to solve them. We already know."
  Q8 p.8: "We started CBPR work back in Savanna in 1999 ... I have a study that the community of Hudson Hill did ... it's all about health. Because what? Health is our wealth."
  Q9 p.6: "subject yourself to the tyranny of the people, not the tyranny of the government."
Bioremediation review (122 pages; seeds monitored natural attenuation; bioremediation; community; uncertainty; long-term). 805 blocks; lift bioremediation 1.83, community 1.74.
  The selected blocks are DOE programme description and references; no sentence is taken into the paper.
What it binds. (i) Q1 is a judgement on an agency's negative conclusion drawn without adequate analysis. It parallels the manuscript's rule that an unresolved
  contrast is not an absent effect; it is not evidence about Savannah port air and does not convert any CEAR null into a finding. (ii) Q2-Q3 are the
  community's own statement of the support problem in S9 (sensor, census unit, HOLC polygon, perimeter). (iii) Q7 constrains S0 and S8.6: the three asks
  are the analyst's reading until residents confirm them. (iv) Q8 records a Hudson Hill health study that the manuscript has not obtained; request it through Kait.
Sentences earned (8.6): the panel 'Community technical review as precedent'.
