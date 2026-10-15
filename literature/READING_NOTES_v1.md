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
## AN. Count/night v2 read in full, Figure 17's standing, and the aggregation ceiling applied to the figures that ignore it (CEAR v1.0.23, 2026-10-14, Fable)
Sources read off main at 041f30c: met/hh_night_grid_v2.csv (block 1 and block 2 rows complete; block 4 rows truncated by the connector),
met/hh_night_jointcorr_v2.csv (complete), met/hh_count_covdiagnostics_v2.csv (ctrl25 Brampton--Louisville, both residualizations, lags 1/3/7,
blocks 1/2/4; the summer24/pre26/post26 windows and the B--G, L--I pairs are beyond the connector's truncation and are read next turn from an
attachment), COUNT_NIGHT_INITIAL_READING_v2.md, NIGHT_GRID_v02_SPEC.md, night_grid_stdout_v2.txt, hh_night_grid_v02.py, hh_port_trend.py.

### AN.1 Night share, 20:00--05:00, mean daily all-vehicle share on jointly complete weekdays
Levels (block 1): Brampton E 0.117 (summer24), 0.129 (ctrl25), 0.112 (pre26), 0.111 (post26); Brampton W 0.119, 0.120, 0.107, 0.112;
Louisville E 0.082, 0.080, 0.082, 0.076; Louisville W 0.090, 0.093, 0.089, 0.085. The night share on Louisville is two thirds of Brampton's
in every window; the ordering of the streets is a fixed property, not a window effect.
Contrasts whose one-week-block interval excludes zero: post26-ctrl25 Brampton E -1.86 pp [-2.66, -1.05]; post26-ctrl25 Louisville W -0.73 pp
[-1.72, -0.005], boundary; post26-summer24 Louisville E -0.58 pp [-1.18, -0.08]. Against pre26, all four night contrasts cross zero. No channel
excludes zero against both pre-year baselines. Block-2 intervals widen the ctrl25 levels on Brampton E and do not reverse any sign.
Reading. ctrl25 is the high-night window on Brampton (0.129 against 0.112--0.117 in the other three), so the only clear night contrast is a
contrast against the one window that sits above the rest, which is the A2 one-baseline problem the spec anticipated. The night share of
post26 is within the range of its three predecessors on every channel.

### AN.2 Where the post26 difference actually lies: dusk, not night
post26-ctrl25 dusk (17--20) Brampton E +3.09 pp [+2.29, +3.79], Brampton W +2.38 pp [+1.45, +3.39]; post26-summer24 dusk Brampton E +1.75 pp
[+0.92, +2.54], Brampton W +1.31 pp [+0.17, +2.43]; post26-pre26 dusk Brampton E +1.27 pp [+0.60, +1.98]. Brampton's dusk share rises
against all three baselines in the eastbound channel and against two in the westbound. Louisville's dusk share falls against summer24
(E -1.26 pp [-2.12, -0.26]; W -1.84 pp [-2.56, -1.19]) and is flat against ctrl25 and pre26. Louisville's day share (08--17) rises against
summer24 (+1.89 and +1.82 pp, both excluding zero) and against ctrl25 eastbound (+0.91 pp [+0.19, +1.84]).
Reading. The one shift that survives every baseline is a redistribution of Brampton's weekday profile toward 17--20, with Louisville's
profile moving toward 08--17. Neither is a night increment. The dusk bin is the bin AE-2 (Seinfeld p. 950) places at the stability transition,
so the physics cannot classify the hours in which the count shift sits; the count side can report the shift, the receptor side cannot yet
attach a sink to it.

### AN.3 Within-window stationarity (second half minus first half)
Night: summer24 Brampton W -1.76 pp [-2.81, -0.87] (block 1 and 2) and pre26 Louisville E -1.08 pp [-1.84, -0.09] exclude zero; the rest cross.
Dusk: pre26 Louisville E -2.47 pp [-3.60, -1.48]; day: pre26 Louisville E +1.79 pp [+0.39, +3.21]; dawn: pre26 Louisville E +1.76 pp
[+0.94, +2.30]. post26 is stationary in every bin and channel. Reading. The pre26 window drifts on Louisville eastbound within its 79 days;
the ctrl25 and post26 windows do not. A pre26 contrast on Louisville E is therefore a contrast against a moving baseline, and the summer24
night drift on Brampton W is a second instance. The pooled hour-of-day profile within a window is admissible for post26 and ctrl25 and is
not admissible for pre26 Louisville E.

### AN.4 Joint intervals: the channels are coupled under the bootstrap
Correlation of the night-contrast draws across channels (post26-ctrl25, block 1): Louisville E--W 0.84, Brampton E--W 0.65, Brampton E--Louisville
E 0.56, Brampton E--Louisville W 0.55, Brampton W--Louisville E 0.47, Brampton W--Louisville W 0.43. Against pre26 the cross-street
correlations fall to 0.12--0.35; against summer24 Brampton W--Louisville E is -0.02. Reading. Four pointwise intervals on four channels
are not four tests; the effective number is nearer two against ctrl25 and nearer three against pre26. The spec's joint-interval Oath is
owed and is now computable from these draws; a Bonferroni reading of the four night contrasts against ctrl25 leaves only Brampton E.

### AN.5 Count covariance diagnostics, ctrl25 Brampton--Louisville (the part the connector returned)
rho0 0.52 (window-mean residualization) and 0.49 (weekday-linear), intervals wide (block 1: [0.07, 1.07] and [-0.02, 1.11]). Cross-covariance
asymmetry positive at every lag, 0.16 (lag 1), 0.32 (lag 3), 0.20 (lag 7); its interval excludes zero at lag 3 block 1 [0.01, 0.67] and at
lag 7 block 4 [0.14, 0.25] and crosses elsewhere. rho_ba at lag 3 is -0.33 [-0.63, -0.08] (block 1) and [-0.68, -0.07] (block 2): Louisville's
residual three business days earlier is negatively related to Brampton's today. Separability residuals a and b are within +-0.15 of zero with
intervals that cross zero at lags 1 and 3 and exclude it narrowly at lag 7 block 4 (a [0.005, 0.39], b [0.005, 0.27]). kappa_guarded is
unusable: NaN at lag 3, 149--415 valid draws of 600. Reading. The additive diagnostics are the ones to carry, as the initial reading said. On
this window and pair the count residuals are consistent with separability at lags 1 and 3 and marginally not at lag 7 with three blocks,
which is too few blocks to carry; the asymmetry sign (Louisville leads Brampton at lag 3, negatively) is the first directional statement the
counts have produced, and it is exploratory, conditional on ctrl25 alone, and not causal. The three remaining windows decide whether the
sign persists.

### AN.6 The aggregation ceiling and the figures that cross it
Section 5/7's screening (kappa separability, Gneiting fit, Driscoll--Kraay bandwidth) licensed aggregation of the receptor record up to the
day and not beyond; the ceiling exists because the seasonal and diurnal components are resolved at the day and lost at the year. Two
figures in the current build aggregate past it. (i) The port-trend panel (hh_port_trend.py, fig_port_trend) computes a within-month contrast
(port-share days minus other days of the same month), which is admissible because each month's contrast is a difference between days of
one month and the seasonal mean cancels; the 12-month centred mean of that monthly series is a smoother and is also admissible; the
by-year table printed to the console (mean of monthly excesses by calendar year, port_days summed) is not, because it weights months
equally regardless of n_port_days and reports a yearly level after the screening said the yearly level is where the information is lost.
Remedy: the caption and 8.4 cite the monthly contrast and the trend coefficient h (share x t, estimated on daily data with month-of-year
effects, HC1 and month-block bootstrap), and the by-year sentence is withdrawn or restated as "the 12-month centred mean of the within-month
contrast", which is what the figure draws. (ii) Figure 17 v1 pooled hours within a 79-day window; v2's first/second-half rows (AN.3) are the
stationarity check the pooling needed, and they pass for post26 and ctrl25.
Two metrics were never screened at all: the SO2 hourly record at 1002 and the Drakewell daily counts. hh_metric_screen.py v0.1 (this turn,
selftest passes) runs the same battery -- distribution and log-normality above MDL, sequential variance shares for hour/dow/month and the
hour x month interaction, residual autocorrelation and the independence lag, and the hour -> day -> week -> month -> year ladder with the
between-level variance share -- so that the ceiling for SO2 and for counts is stated from the data before 8.4.5 or 8.2 aggregate either.
Spatial separability for SO2 is untestable with one site and is said so; for counts it is hh_count_septest's.

### AN.7 What Figure 17 may now be cited for
"Across the three pre-windows the weekday night share (20--05) on Brampton Road and Louisville Road is unchanged after the opening within
one-week-block intervals, except Brampton eastbound against the 2025 control alone; the shift the counts do record is Brampton's evening
share (17--20) rising by 1.3--3.1 pp against every baseline and Louisville's daytime share rising against two. The intervals are pointwise
and the channels are correlated at 0.4--0.8 under the bootstrap." Status in tab:adm: none changes. The caption lives in tex_staged/
fig17_caption_v2.tex and the 8.2 Oath line in tex_staged/sec82_count_oath_v2.tex until the live anchors are pasted.

### AN.8 Open before the next TeX patch
(1) attach met/hh_count_covdiagnostics_v2.csv whole (the other three windows and two pairs); (2) paste findstr /N for "fig:nightgrid",
"fig:porttrend" (or the port-trend label in use) and "by year" so the two captions and the by-year sentence can be anchored; (3) run
hh_metric_screen.py on the machine and paste the two printed tables; its outputs go to met/.
## AO. SO2 at 1002 and the Drakewell counts through the screening battery (hh_metric_screen.py v0.1, run 2026-10-14; CEAR v1.0.23, Fable)
Sources: met/hh_metric_screen_so2_v1.csv (complete), metric_screen_stdout_v1.txt (the connector returned the SO2 block and the count rows for
030159, 290103, 290178 and the first half of 290189; the legacy-street rows 510107, 510649, 510129, 511113, 510138 are beyond its truncation
and are read next turn from a findstr paste).

### AO.1 SO2 1002, hourly ppb, 2024-01-01 to 2026-09-01, n = 22,383 valid hours
Distribution. Median 1.2, q95 3.0, q99 13.9; skewness 9.8, excess kurtosis 134. 87.5 percent of hours are at or below the 2 ppb MDL. Above the
MDL (n = 2,788) the log values still carry skewness 1.5 and excess kurtosis 1.5 with median log 0.96 (2.6 ppb) and q99 log 3.57 (35 ppb):
the above-MDL hours are themselves a mixture of a near-MDL body and an episode tail, not one log-normal population. Reading. The record is a
censored, intermittent episode series, not a continuous concentration field. A mean of SO2 at any level is a mean of a floor with a tail on
it, so the admissible statistics are the exceedance frequency (share of hours above MDL) and the magnitude of the exceeding hours -- the two
hh_port_trend.py already carries as share_ge_mdl and mean_ge_mdl -- and the 8.4.4/8.4.5 episode language is the correct form for this
metric; a monthly or yearly SO2 mean is not.
Seasonality. Hour-of-day explains 2.5 percent of variance, month 3.2, day-of-week 0.1, the hour x month interaction 2.0; the residual is 94
percent. Reading. There is no diurnal or seasonal profile to pool or to lose; the diurnal argument that governs PM2.5 (midday unstable
maximum) does not transfer to SO2 at this site, and the stack-tracer reading (S, Seinfeld p. 989) is consistent with a signal that arrives
when the plume does and not on a clock.
Dependence. Residual acf 0.72 at 1 h, 0.23 at 24 h, 0.12 at 168 h; first lag with |acf| below 0.1 is 32 h. Reading. Episodes persist for a
day and a half; any block bootstrap on SO2 hours needs blocks of two days or longer, and the 24-h and 168-h autocorrelations are what a
weekday-cycle reading would mistake for a schedule.
Aggregation ladder (between-level share of total variance). Day 0.33, week 0.16, month 0.11, year 0.05; median within-day CV 0.18, within-month
1.21, within-year 1.65. Reading. The day already discards two thirds of the variance and the year 95 percent; the SO2 ceiling sits below the
PM2.5 ceiling -- at the hour, organised into episodes -- and the figure that compares SO2 across windows must compare episode counts and
magnitudes, not means. tab:so2 and fig_so2cp are to be audited against this before any sentence in 8.4.5 is kept.

### AO.2 Counts, non-legacy stations (weekday window rows only, via hh_count_septest.load_daily)
Month explains 1--5 percent and weekday 7--57 percent of the variance of heavy and total counts at 290103, 290178 and 290189 (n = 199--222
weekdays); 030159 has 17 rows and is not read. Residual acf at one business day is 0.04--0.41, at seven 0.17 or less, and the independence lag
is 1--5 business days. Between-level share: week 0.15--0.41, month 0.03--0.22, year 0.00--0.06. Reading. On the counts the dominant structure
is the weekday, not the season; one-week blocks (the bootstrap's choice) exceed the independence lag on every channel read so far; monthly
aggregation keeps a fifth of the variance at most and the year keeps none, so the count ceiling is the week, and the heavy-dose-by-month
remark after tab:tadawin (v7.76) and the heavy-vehicle year-on-year ratios (x1.52, x0.75) are month and year statements made on a series
whose month and year levels hold 3--22 and 0--6 percent of its variance. They are to be restated as weekly-block contrasts or withdrawn
when the legacy-street rows confirm the pattern.

### AO.3 Figure 10 (fig_port_trend) anchors
findstr found no "by year" and no "excess_12m" in the TeX, so the by-year sentence is not in the manuscript; the caption at L1552 is the one
object left to audit for the monthly-vs-yearly basis. Its text is requested.

### AO.4 Carried into the TeX this turn (patch_v7100w.py)
Figure 17 caption rebuilt on the v2 tables; the 8.2.1 sentence rebuilt as one period; the count-side separability Oath as a two-argument dlw
after the Louisville-arc multiprocess line. Not carried: the SO2 ceiling sentence (8.4.5 anchor needed) and the count ceiling sentence
(legacy rows needed).
## AP. Legacy-street count screen, block length, and the Figure 10 caption audit (CEAR v1.0.23, 2026-10-14, Fable; TeX v7.100w = a81719a, 405,656 chars, 78bc4e8dde54)
Sources: TL's findstr of met/hh_metric_screen_counts_v1.csv for 510107, 510649, 510129, 511113, 510138; L1552 of the TeX (fig:porttrend caption);
the findstr hits for tab:so2cp, fig_so2cp, share_ge_mdl, tab:tadawin.

### AP.1 Legacy streets through the battery (weekday window rows)
Brampton 510107 heavy, E/W: month 0.146/0.146, weekday 0.066/0.077, residual 0.79/0.78; acf_1 0.44/0.44, acf_7 0.16/0.15; independence lag 8/10
business days; between-level share week 0.48/0.47, month 0.39/0.37, year 0.16/0.15. Louisville 510649 heavy, E/W: month 0.087/0.057, weekday
0.095/0.046; acf_1 0.37/0.38; independence lag 16/10; week 0.48/0.54, month 0.34/0.31, year 0.25/0.21. Louisville total: month 0.25/0.29 (the
only strongly seasonal count series), acf_1 0.56/0.57, independence lag 7/7, week 0.71/0.72. I-516 510129 heavy N/S: independence lag 4/10,
week 0.38/0.45, month 0.23/0.32, year 0.15/0.26. Grange 511113 heavy E/W: independence lag 10/9, week 0.46/0.40, month 0.39/0.34, year 0.22/0.17.
Camera site 510138 heavy N/S: acf_1 0.75/0.88, acf_30 0.40/0.51, independence lag 60/undefined, week 0.78/0.92, month 0.70/0.88, year 0.66/0.86 --
a trend, not a count process; this is the classifier event (F8 share 0.13 -> 0.02) seen from the autocorrelation side, and it confirms the
tab:heavydose decision to set the camera sites aside.
Reading. Three things follow and one is consequential. (i) The weekday is not the dominant structure on the legacy streets as it was on the
feeder stations (AO.2): month and weekday are of one size, 5--15 percent each, and 78--82 percent is residual. (ii) The month level keeps a
third of the heavy variance on Brampton, Louisville and Grange, so the heavy-dose-by-month remark after tab:tadawin is admissible at the month
for these streets, and the summer-to-summer ratios of tab:heavydose are window contrasts, not yearly means; the year level (0.15--0.25) is the
one to avoid. (iii) The independence lag on the legacy heavy series is 8--16 business days: longer than the one-week block every count bootstrap
in the TeX uses (tab:tadawin 2,000-draw weekly blocks; tab:heavydose weekly blocks; hh_count_septest and hh_night_grid_v02 block_weeks=1 as the
headline row). One-week blocks under-cover the dependence and their intervals are too narrow; the two- and four-week rows the v2 scripts
already compute are the ones to read, and tab:tadawin and tab:heavydose owe a re-run at block lengths of two and four weeks before their
intervals are cited as 95 percent. The Fig. 17 caption written in v7.100w cites one-week intervals; its block-4 rows were beyond the
connector's truncation and are read next turn from a paste, after which the caption's numbers move to the four-week row.

### AP.2 Figure 10 (fig:porttrend) caption audit, L1552
The caption draws (a) the monthly within-month contrast with the twelve-month centred mean, (b) the same series folded on calendar month with
2017--2025 in grey and 2026 in rust, (c) monthly SO2 p99 and share at or above the MDL. No yearly aggregate is drawn or stated; the by-year
table exists only in hh_port_trend.py's console print. Panel (b) is a by-year comparison of monthly contrasts, which is the admissible form
(AN.6). Panel (c)'s two statistics are exactly the exceedance frequency and exceedance magnitude the SO2 gauge (AO.1) permits, with the
share statistic already marked as the calibration record in tab:so2place. The caption stands. The yearly statements in the manuscript are
tab:heavydose's winter-to-winter ratios and the v7.76 remark's "back to 2024 levels", both of which AP.1(ii)--(iii) now qualify by block
length rather than by level. If the figure TL has in mind as "Fig 10" is another one, its number in the compiled PDF is the thing to paste.

### AP.3 Carried into the TeX (patch_v7100x.py)
Two dl lines: the count ceiling as a Note after the tab:tadawin Note in the 8.2 panel; the SO2 ceiling as a Gauge after the SO2 floor Gauge in
the 8.4 panel. Each cites hh_metric_screen.py and its CSV. Not carried: the block-length re-run of tab:tadawin and tab:heavydose (a script
change, hh_tada_season.py / the tadawin bootstrap, to accept block_weeks 1/2/4 and print all three), and the Fig. 17 caption's move to the
four-week row.

### AP.4 Open
(1) paste the block_weeks=4 window_contrast night and dusk rows of met/hh_night_grid_v2.csv; (2) attach met/hh_count_covdiagnostics_v2.csv whole;
(3) name which script writes met/tada_extract_window_summary_v1.csv (tab:tadawin's source) so its bootstrap gains the block-length argument;
(4) the compiled PDF's figure numbering for the "Fig 10" question.
## AQ. Block length on 79-day windows: the four-week rows, the artefact, and the interval of record (CEAR v1.0.23, 2026-10-14, Fable; TeX v7.100x = b0185e8, 407,967 chars, 3e7e277e33cf)
Sources: TL's paste of the block_weeks=4 window_contrast rows of met/hh_night_grid_v2.csv; hh_tada_extract_summary.py v0.2 (which does not
contain the tab:tadawin bootstrap -- that code was v0.1's and was lost with its sandbox); hh_tada_window.py v0.1 fixture runs this turn.

### AQ.1 What the four-week rows show
Night, post26-ctrl25, four-week blocks: Brampton E -1.86 pp [-2.63, -1.25], Brampton W -0.81 [-1.82, -0.11], Louisville E -0.42 [-0.81, -0.02],
Louisville W -0.73 [-1.26, -0.12] -- all four now exclude zero where at one-week blocks two did. Against summer24 and pre26 every night
contrast still crosses zero. Dusk: Brampton E +3.09 [+2.44, +3.65], W +2.38 [+1.72, +3.34] against ctrl25; +1.75 [+0.63, +2.54] and
+1.31 [+0.65, +2.22] against summer24; +1.27 [+0.77, +2.20] against pre26 (W crosses); Louisville W -1.84 [-2.40, -1.36] against summer24.
Every four-week interval is narrower than its one-week counterpart.

### AQ.2 Why narrower is wrong, shown on a fixture
A 79-day window holds 57 weekdays: twelve one-week blocks, six two-week, three four-week. On an AR(0.6) daily series with a planted +30
step (Monte Carlo sd of the window contrast 9.7, 95 percent width 37.9 over 400 replicates), the calendar-block bootstrap gives widths
34.1 / 25.6 / 17.3 at one / two / four weeks and the moving-block bootstrap (Kunsch) 28.7 / 24.5 / 18.6: both narrow as the block grows,
because a resample of three blocks has ten distinct outcomes and a variance biased down by (k-1)/k, and the moving scheme still draws
only ceil(n/L) blocks. The night grid's block_weeks=4 rows are that artefact; their exclusion of zero on Louisville is not evidence the
one-week rows lacked. The v7.100x Note's instruction to read the two- and four-week rows pointed the wrong way and is corrected in
v7.100y (patch_v7100y.py).

### AQ.3 The interval of record
Difference of window means with AR(1) effective sample sizes, n_eff = n(1-rho)/(1+rho) from the lag-1 autocorrelation of the within-window
residual, and a t critical value on n_eff(post)+n_eff(base)-2: coverage 0.94 on the fixture over 300 Monte Carlo windows (one-week
calendar blocks about 0.85; Bartlett HAC at bandwidth 5, 0.89). It is the count-side form of the Driscoll--Kraay correction the receptor
side already uses, which is the consistency the manuscript wants. hh_tada_window.py v0.1 computes it beside the one/two/four-week
calendar and moving-block intervals for every station and contrast (post26 minus pre26, ctrl25, summer24), writes
met/tada_window_blocks_v1.csv, and its selftest reproduces the +30, the collapse (34.1 -> 17.3) and the ar1_neff width (38.4 against 37.9).
tab:tadawin's intervals are to be re-cited from the ar1_neff rows once TL runs it; tab:heavydose (hh_tada_season.py) and hh_night_grid_v02
owe the same interval, and the Fig. 17 caption keeps its one-week numbers until then rather than moving to the four-week row.

### AQ.4 Open
(1) run hh_tada_window.py and paste the printed legacy/approach table; (2) attach met/hh_count_covdiagnostics_v2.csv whole; (3) the compiled
PDF's figure numbering for TL's "Fig 10" question (the fig:porttrend caption stands, AP.2).
## AQ. Block length on 79-day windows: the four-week rows, the artefact, and the interval of record (CEAR v1.0.23, 2026-10-14, Fable; TeX v7.100x = b0185e8, 407,967 chars, 3e7e277e33cf)
Sources: TL's paste of the block_weeks=4 window_contrast rows of met/hh_night_grid_v2.csv; hh_tada_extract_summary.py v0.2 (which does not
contain the tab:tadawin bootstrap -- that code was v0.1's and was lost with its sandbox); hh_tada_window.py v0.1 fixture runs this turn.

### AQ.1 What the four-week rows show
Night, post26-ctrl25, four-week blocks: Brampton E -1.86 pp [-2.63, -1.25], Brampton W -0.81 [-1.82, -0.11], Louisville E -0.42 [-0.81, -0.02],
Louisville W -0.73 [-1.26, -0.12] -- all four now exclude zero where at one-week blocks two did. Against summer24 and pre26 every night
contrast still crosses zero. Dusk: Brampton E +3.09 [+2.44, +3.65], W +2.38 [+1.72, +3.34] against ctrl25; +1.75 [+0.63, +2.54] and
+1.31 [+0.65, +2.22] against summer24; +1.27 [+0.77, +2.20] against pre26 (W crosses); Louisville W -1.84 [-2.40, -1.36] against summer24.
Every four-week interval is narrower than its one-week counterpart.

### AQ.2 Why narrower is wrong, shown on a fixture
A 79-day window holds 57 weekdays: twelve one-week blocks, six two-week, three four-week. On an AR(0.6) daily series with a planted +30
step (Monte Carlo sd of the window contrast 9.7, 95 percent width 37.9 over 400 replicates), the calendar-block bootstrap gives widths
34.1 / 25.6 / 17.3 at one / two / four weeks and the moving-block bootstrap (Kunsch) 28.7 / 24.5 / 18.6: both narrow as the block grows,
because a resample of three blocks has ten distinct outcomes and a variance biased down by (k-1)/k, and the moving scheme still draws
only ceil(n/L) blocks. The night grid's block_weeks=4 rows are that artefact; their exclusion of zero on Louisville is not evidence the
one-week rows lacked. The v7.100x Note's instruction to read the two- and four-week rows pointed the wrong way and is corrected in
v7.100y (patch_v7100y.py).

### AQ.3 The interval of record
Difference of window means with AR(1) effective sample sizes, n_eff = n(1-rho)/(1+rho) from the lag-1 autocorrelation of the within-window
residual, and a t critical value on n_eff(post)+n_eff(base)-2: coverage 0.94 on the fixture over 300 Monte Carlo windows (one-week
calendar blocks about 0.85; Bartlett HAC at bandwidth 5, 0.89). It is the count-side form of the Driscoll--Kraay correction the receptor
side already uses, which is the consistency the manuscript wants. hh_tada_window.py v0.1 computes it beside the one/two/four-week
calendar and moving-block intervals for every station and contrast (post26 minus pre26, ctrl25, summer24), writes
met/tada_window_blocks_v1.csv, and its selftest reproduces the +30, the collapse (34.1 -> 17.3) and the ar1_neff width (38.4 against 37.9).
tab:tadawin's intervals are to be re-cited from the ar1_neff rows once TL runs it; tab:heavydose (hh_tada_season.py) and hh_night_grid_v02
owe the same interval, and the Fig. 17 caption keeps its one-week numbers until then rather than moving to the four-week row.

### AQ.4 Open
(1) run hh_tada_window.py and paste the printed legacy/approach table; (2) attach met/hh_count_covdiagnostics_v2.csv whole; (3) the compiled
PDF's figure numbering for TL's "Fig 10" question (the fig:porttrend caption stands, AP.2).
## AR. The rebuilt tab:tadawin bootstrap reproduces the published table; the interval of record is added; one sandbox miss (CEAR v1.0.23, 2026-10-14, Fable; TeX v7.100y = 30877ff, 408,716 chars, 88c4ffe39902)
Sources: tada_window_stdout_v1.txt and met/tada_window_blocks_v1.csv on main (the v0.1 run: calendar blocks only, 19 stations, 336 rows);
tab:tadawin at L1560 and the 8.2 dl lines L1467--1471 (TL's findstr of 16:21); hh_tada_season.py v0.1.2 (attached).

### AR.1 Reproduction
The v0.1 calendar-block rows match the lost 2026-10-09 run to the unit on every quoted number: Brampton east of Main +3.9 [-16.5, +21.5]
against pre26 and +40.4 [+23.6, +53.7] against ctrl25 (TeX: +4 [-19, 24], +40 [22, 54]); Louisville +33.9 [+2.4, +63.3] and -42.3 [-73.3, -10.2]
(TeX: +34 [5, 63], -42 [-74, -12]); Parkway +340.5 against pre26 (TeX +341 [-131, 660]; here [-55, 712] -- the one interval that differs,
and the Parkway's weeks are the ones with the week-of-13-July step, so block alignment moves it); Grange +379.0 [+244, +510] against ctrl25
(TeX +379 [222, 516]). The tab:tadawin estimates are therefore reproducible from the Drakewell dailies by a script that exists on main, which
the v7.49 citation lacked since its sandbox was lost.

### AR.2 What the full station table adds
I-516 (510129): +245 [+49, +399] against ctrl25 and +560 [+334, +768] against summer24 on 33 post-opening weekdays, +158 [-45, +330]
against pre26 -- the approach road's heavy count is up against both prior years, which is the same reading as Grange and the Parkway
(conservation at the merge, tab:tadawin's takeaway) and not evidence on the legacy split. Brampton against summer24: -12 [-43, +16];
Louisville against summer24: +66 [+38, +97] -- the third baseline reverses Louisville's sign against ctrl25 (-42) and agrees with pre26 (+34),
so the ctrl25 comparison is again the odd one of three, exactly as in the night grid (AN.1). The sentence in 8.2 and in \lead{Route adoption}
("12 percent below the same weeks of 2025 and 12 percent above the eleven weeks before opening, so the two comparisons disagree in sign")
gains its third term: 21 percent above summer 2024.

### AR.3 Block length on these rows
Four-week calendar intervals are narrower than one-week on 13 of 15 legacy/approach contrasts (Louisville vs pre26 is the exception, where
three blocks of unequal size widen it); the Parkway's four-week interval excludes zero on all three baselines where the one-week does on none
-- the small-m artefact of AQ.2 in the live data. None of these rows is the interval of record; v0.1.1 writes the ar1_neff rows beside them.

### AR.4 Tooling this turn
hh_tada_window.py v0.1.1 (the v0.1 on main had the pandas truth-value error in its selftest and no ar1/moving rows -- the Downloads copy of
16:40 was the first build, not the one tested); hh_ar1_interval.py v0.1 (ar1_ci, ar1_diff) as the shared module; patch_season_v02.py adds
ctrl25_ar1lo/hi and post26_ar1lo/hi beside hh_tada_season.py's weekly-block intervals by a same-line edit (indentation untouched). The night
grid's contrasts are shares on jointly complete days across two streets; its ar1 form is a per-channel difference of window means of the
daily share and is written next, after the covariance table is read whole.

### AR.5 Page 44 overflow
TL reports the eighth paragraph of the FEM panel on p. 44 running past the margin and the page. The v7.100x Gauge line sits in the 8.4 panel
and is the newest long dl there; whether it is the culprit is settled by the log: the Overfull hbox lines with their input line numbers are
requested, and the fix is a discretionary break or a shorter clause, not a width change to the panel.
## AR. The rebuilt tab:tadawin bootstrap reproduces the published table; the interval of record is added; one sandbox miss (CEAR v1.0.23, 2026-10-14, Fable; TeX v7.100y = 30877ff, 408,716 chars, 88c4ffe39902)
Sources: tada_window_stdout_v1.txt and met/tada_window_blocks_v1.csv on main (the v0.1 run: calendar blocks only, 19 stations, 336 rows);
tab:tadawin at L1560 and the 8.2 dl lines L1467--1471 (TL's findstr of 16:21); hh_tada_season.py v0.1.2 (attached).

### AR.1 Reproduction
The v0.1 calendar-block rows match the lost 2026-10-09 run to the unit on every quoted number: Brampton east of Main +3.9 [-16.5, +21.5]
against pre26 and +40.4 [+23.6, +53.7] against ctrl25 (TeX: +4 [-19, 24], +40 [22, 54]); Louisville +33.9 [+2.4, +63.3] and -42.3 [-73.3, -10.2]
(TeX: +34 [5, 63], -42 [-74, -12]); Parkway +340.5 against pre26 (TeX +341 [-131, 660]; here [-55, 712] -- the one interval that differs,
and the Parkway's weeks are the ones with the week-of-13-July step, so block alignment moves it); Grange +379.0 [+244, +510] against ctrl25
(TeX +379 [222, 516]). The tab:tadawin estimates are therefore reproducible from the Drakewell dailies by a script that exists on main, which
the v7.49 citation lacked since its sandbox was lost.

### AR.2 What the full station table adds
I-516 (510129): +245 [+49, +399] against ctrl25 and +560 [+334, +768] against summer24 on 33 post-opening weekdays, +158 [-45, +330]
against pre26 -- the approach road's heavy count is up against both prior years, which is the same reading as Grange and the Parkway
(conservation at the merge, tab:tadawin's takeaway) and not evidence on the legacy split. Brampton against summer24: -12 [-43, +16];
Louisville against summer24: +66 [+38, +97] -- the third baseline reverses Louisville's sign against ctrl25 (-42) and agrees with pre26 (+34),
so the ctrl25 comparison is again the odd one of three, exactly as in the night grid (AN.1). The sentence in 8.2 and in \lead{Route adoption}
("12 percent below the same weeks of 2025 and 12 percent above the eleven weeks before opening, so the two comparisons disagree in sign")
gains its third term: 21 percent above summer 2024.

### AR.3 Block length on these rows
Four-week calendar intervals are narrower than one-week on 13 of 15 legacy/approach contrasts (Louisville vs pre26 is the exception, where
three blocks of unequal size widen it); the Parkway's four-week interval excludes zero on all three baselines where the one-week does on none
-- the small-m artefact of AQ.2 in the live data. None of these rows is the interval of record; v0.1.1 writes the ar1_neff rows beside them.

### AR.4 Tooling this turn
hh_tada_window.py v0.1.1 (the v0.1 on main had the pandas truth-value error in its selftest and no ar1/moving rows -- the Downloads copy of
16:40 was the first build, not the one tested); hh_ar1_interval.py v0.1 (ar1_ci, ar1_diff) as the shared module; patch_season_v02.py adds
ctrl25_ar1lo/hi and post26_ar1lo/hi beside hh_tada_season.py's weekly-block intervals by a same-line edit (indentation untouched). The night
grid's contrasts are shares on jointly complete days across two streets; its ar1 form is a per-channel difference of window means of the
daily share and is written next, after the covariance table is read whole.

### AR.5 Page 44 overflow
TL reports the eighth paragraph of the FEM panel on p. 44 running past the margin and the page. The v7.100x Gauge line sits in the 8.4 panel
and is the newest long dl there; whether it is the culprit is settled by the log: the Overfull hbox lines with their input line numbers are
requested, and the fix is a discretionary break or a shorter clause, not a width change to the panel.
## AS. The count-side interval made Bayesian: hh_window_bayes.py v0.1 (CEAR v1.0.23, 2026-10-14, Fable; main 3c97341)
TL's question: still Bayesian all the way? The receptor side is (normal--gamma DLMs, the MDM, Bayes factors, posterior probabilities in
tab:pool and tab:hac). The count side's intervals were not: tab:tadawin and tab:heavydose carried block bootstraps, and the ar1_neff t interval
of AQ.3 was a frequentist stopgap chosen for calibration. It is superseded this turn and stays on file as a check, not as a result.

### AS.1 The model
y_t = mu + delta 1[post26] + e_t, e_t = rho e_{t-1} + eps_t, on the two windows in calendar order with the inter-window gap as a stationary
restart (Prais--Winsten weight sqrt(1 - rho^2) on each window's first day). Reference prior on (mu, sigma^2); Zellner g-prior on delta with
g = n (unit information), so BF10 for a step against no step is closed-form (Liang et al. 2008; Robert 2007 ch. 4); rho uniform on a grid of
191 points over (-0.95, 0.95), integrated exactly -- the delta posterior is a mixture of Student-t densities over the rho grid, nothing is
sampled. The reference-prior (g -> infinity) interval is reported beside the g-prior one; it coincides in form with the ar1_neff interval,
which is the bridge from AQ.3. GARCH is not in scope: no estimand in Section 8 is a conditional variance, and the screens (AO, AP) show
weekday and seasonal means with AR(1)-type memory, not volatility clustering.

### AS.2 Selftest (AR(0.6) daily, planted +30, 57-weekday windows)
delta 36.6 [12.8, 59.5] with g = n; rho 0.57 [0.43, 0.71]; log10 BF10 2.62. Null series: log10 BF10 -0.93 and the interval covers zero.
Reference-interval coverage 0.958 over 120 Monte Carlo windows (ar1_neff 0.94; one-week calendar blocks about 0.85; four-week 0.6).
Output per station x baseline: posterior mean and 95 percent credible interval of delta, Pr(delta < 0), rho posterior, log10 BF10, the
reference interval, the plain difference of means. met/hh_window_bayes_v1.csv.

### AS.3 What it is for in the TeX
tab:tadawin's two contrast columns become posterior means with credible intervals and gain Pr(delta < 0) and log10 BF10, in the form of
tab:pool; the 8.2 dl lines L1467--1471 cite the same rows; tab:heavydose's ctrl25/post26 intervals follow by the single-window form (ar1_ci
is the reference-prior case of the same model with delta absent). The night grid's per-channel share contrasts take the same model on the
daily share series, written after the covariance table is read whole. The derivation panel in 8.2 gains one line stating the model and
its priors; the Section 5/7 parallel (DK on the receptor side, AR(1)-integrated normal--gamma on the count side) is the sentence that
reconciles the two sides' error models.

### AS.4 Hyper-modern, queued and not built tonight
(i) Gaussian-process regression with a Matern-3/2 kernel on the weekday series and a step mean, rho replaced by a length scale -- the
screens' independence lags (8--16 business days) are the prior centre for that length scale; (ii) a negative-binomial state-space model for
the heavy counts when a station's daily mean falls below ~50 (none of the five core stations does); (iii) the shelf's
"Air Quality Monitoring and Advanced Bayesian Modelling" (Li, Hoi, Mok, Yuen 2023) goes through hh_reading_terms / hh_reading_graph next for
the receptor-side analogue of (i). Each is a method change with a citation owed before it enters Section 8.

### AS.5 Page 44
No Overfull line in prelim_log.txt, so the box that leaves the page is not a paragraph overflow but a box that cannot break across pages (a
dl or a tcolorbox inside a float or a minipage). The lines of the FEM panel are requested with their numbers so the culprit is anchored.
## AT. The Autumn-2025 panel leaves the page; the Section 8 wall-of-text audit as a tool (CEAR v1.0.23, 2026-10-14, Fable; main 4f6eb0a)
TL: "Autumn 2025, and a logistics hypothesis tested" is still out of page, severely; and in Section 8 every sentence inside the panels is to
be replaced by formal relations -- math and sentential logic in the SIGNPOST idiom -- with only the subject-domain key phrases kept in words.

### AT.1 Why no Overfull line found it
prelim_log.txt has no Overfull hbox. The derivation environment and each dl/dlw line are unbreakable boxes; when a panel's total set height
exceeds the column page, LaTeX floats the box off the bottom without an hbox warning (an Overfull vbox is reported only for fixed-height
boxes, and the derivation is not one). The cure is therefore not a width change but either (i) the panel split into two derivation
environments at a line boundary, or (ii) its lines shortened to relations, which (AT.2) the rule already demands. Both at once is the
intended outcome for the Autumn-2025 panel.

### AT.2 hh_tex_prose_audit.py v0.1
Two measures over Section 8 (bounded by its \section line and the next). (A) For every dl/dlw line and every prose paragraph: words outside
math, references and the domain lexicon ("prose_words"); characters inside $...$ plus the logical connectives ("math_chars"); the English
verbs, adverbs and adjectives the rule replaces (is/are/stays/moves/falls/shows/finds/leaves/remains..., therefore/so/because/while,
every/only/also/still/now, -ly adverbs); and the ratio prose_words/(1+math_chars). A dl/dlw line with prose_words >= 40 or ratio >= 2 is
flagged "formalise"; one above 1,400 set characters is flagged "long-box". (B) For every derivation: the estimated set length of its lines
in column-pages (4,900 characters per footnotesize column page), flagged "overflow risk" above 0.85. Outputs met/tex_prose_audit_v1.csv
(ranked) and met/tex_derivation_length_v1.csv. Selftest: a relation line passes (prose 0, math 67); a Reading paragraph is flagged (prose
132, verbs 52); four 1,800-character lines give 1.47 pages and the overflow flag.

### AT.3 The formalisation rule, as the rewrite will apply it
Kept in words: domain key phrases (port sector, heavy count, stability class, exceedance, kernel, receptor, window names, street and station
names, instrument names). Replaced: every finite verb and copula by a relation symbol (=, <, >, in, subset, ->, =>, <=>, |-), every causal or
concessive conjunction by a connective (wedge, vee, neg, therefore, because-as-premise-line), every quantifier word by its symbol (forall,
exists, n of N), every hedge by the posterior quantity that licenses it (Pr(.), BF, interval). Each dl line is one relation; each dlw line
is one relation with its sources in the second argument; the Reading paragraph that closes a panel is the one place prose remains, and
it is the periodic-sentence form TL has written out (v1.0.20), one subject, one verb, qualifications before the period.

### AT.4 The Bayesian window contrasts (hh_window_bayes.py, run on the 19 stations)
Legacy streets, posterior mean [95 percent credible], Pr(delta<0), log10 BF10: Brampton vs ctrl25 +40.4 [21.0, 59.6], 0.00, 3.45; vs pre26
+4.4 [-17.8, 26.3], 0.35, -0.99; vs summer24 -10.9 [-50.5, 28.9], 0.72, -0.94. Louisville vs ctrl25 -41.9 [-74.7, -9.7], 0.99, 0.57; vs pre26
+33.8 [1.5, 65.3], 0.02, 0.03; vs summer24 +65.8 [32.4, 98.8], 0.00, 3.20. Approach roads: Grange vs ctrl25 +375 [218, 529], BF 4.71, vs
summer24 +456 [284, 627], BF 5.69, vs pre26 +115 [-78, 305], BF -0.69; I-516 vs summer24 +563 [302, 824], BF 4.04, vs ctrl25 +242 [31, 449],
BF 0.34; Parkway: all three cross zero, BF -0.5 to -0.8. rho posterior means 0.09--0.35 on the legacy and approach heavy series (0.57 on
Brampton against summer24). Reading, in the form the TeX will take: for Brampton, BF10 > 1 against ctrl25 only, with ctrl25 the low-dose
summer on that street (tab:heavydose), so the step is a property of the baseline; for Louisville the three baselines return two signs and
one BF above 1 (summer24, positive) -- the counts rise against the earlier year and fall against the later one, and neither BF against the
2026 pre-window reaches 1; for Grange and I-516 BF10 of 4--6 against both prior years and under 1 against pre26 -- the approach roads were
already up before 15 July. That last clause is the one new statement: the approach-road rise predates the opening by the pre26 window's
own evidence, which the tab:tadawin takeaway ("rose at the opening") does not yet carry.

### AT.5 Open
(1) paste the Autumn-2025 derivation (its \begin{derivation} to \end{derivation} lines with numbers) and the audit's two printed tables; the
rewrite of that panel into relations, split in two, is the next patch; (2) met/hh_count_covdiagnostics_v2.csv whole; (3) tab:tadawin re-cite
from hh_window_bayes_v1 with the "predates the opening" clause.
## AU. The FEM derivation split, the Autumn-2025 panel in relations, two gauges re-formed, tab:tadawin re-cited (CEAR v1.0.23, 2026-10-14, Fable; main 9239359)
Audit of record (hh_tex_prose_audit.py v0.1 on v7.100y): 370 measured lines in Section 8 (99 dl, 58 dlw, 213 prose), 46 flagged formalise.
Derivations above 0.85 column-page: "The FEM against the receptors" 1.55 (L1532--1544, ten lines, 7,603 set characters) -- this is the
box that leaves p. 44; "Network MDM" 0.92; "Counted-road traffic" 0.90; "Carrier gain" 0.87. Worst lines by prose: L1541 Autumn 2025
(203 prose words, 30 verbs/adverbs), L1537 Placebo dates (172), L1069 count Note (129, mine, v7.100y), L1127 SO2 Gauge (101, mine, v7.100x),
L279 Delta-t (98), L1534 Inventory (95), L1540 Trend-not-step (83), L1493 count Oath (82, mine, v7.100w).

### AU.1 patch_v7100z.py
(1) The FEM derivation is split before the Pre-history line into "The FEM against the receptors ..." (Inventory, Window mean, L1536,
Placebo dates, conclusion; about 3,500 characters, 0.71 page) and "Dated changes before tau: pre-history, trend, autumn 2025, and the
lay-berth hypothesis" (Pre-history, Trend-not-step, the four new lines, the trend-without-step conclusion, regulatory standing; about
3,200 characters, 0.65 page). Both fit a column page with margin. (2) L1541 becomes four relation lines: the two dated series as
inequalities over month ranges; H_OT stated as an implication (lay berth 2025-09-11 and hotelling-moves-with-ships => delta_GCT<0 and
delta_OT>0 at every receptor); the test as the fitted deltas with +-1 se and the placebo-grid signs; the verdict as not-H_OT with the
residual at tau under the two-date model. 1,739 characters become 1,618 across four lines, each one relation. (3) My own count Note and
SO2 Gauge are re-formed as relations (1,267 and 833 characters, no finite verbs outside the domain lexicon; the audit will be re-run to
confirm their prose_words fall below 40). (4) tab:tadawin's caption gains one sentence with the posterior form of every legacy and
approach contrast (posterior mean, 95 percent credible interval, log10 BF10) and its takeaway is rewritten: the approach is above both
prior years and not above pre26 (Grange BF10 > 10^4 against 2024 and 2025, < 1 against pre26), so the approach-road rise predates tau;
Louisville's three baselines return two signs with BF10 > 1 on the 2024 contrast only; Brampton's BF10 > 1 on the 2025 contrast only, the
low-dose summer on that street. The tabular body keeps its bootstrap columns until the body patch; caption and body are reconciled by the
sentence naming the two forms.

### AU.2 What the formalisation changes in meaning
Nothing in the Autumn-2025 result moves; the hypothesis is now written as an implication whose consequent is testable at every receptor
(delta_OT > 0), and the verdict is a negation of that implication's consequent at the T640 and a non-dated positive at og and wv, which
is what the prose said in 203 words. The one thing the relations make visible that the prose hid: H_OT's consequent requires delta_OT > 0
as a dated change, and the og/wv grids are positive at nearly every placebo date, so a positive delta_OT there is not a dated change and
cannot support H_OT -- the prose had let "+0.35 and +0.14" sit as if they half-supported it.

### AU.3 Queue for the rule, in audit order
Placebo dates L1537 (172 prose words) and Trend-not-step L1540 (83) in the split panels; Inventory L1534 (95); Delta-t L279 (98) and the
rest of the Carrier-gain panel (0.87 page); the Network-MDM panel (0.92) whose Louisville-arc multiprocess dlw (82) is mine; the
Counted-road panel (0.90). Each is one relation per line with the sources in the second argument; the audit's prose_words column is the
acceptance test, threshold 40, ratio 2. The three remaining 0.87--0.92 panels are below one page and are not split; they shrink as their
lines are formalised.

### AU.4 Open
met/hh_count_covdiagnostics_v2.csv whole (attach); the compiled page count after v7.100z and the audit's new derivation table.
## AV. v7.100z verified; six more panel lines to relations (CEAR v1.0.23, 2026-10-14, Fable; TeX v7.100z = 341b7ee, 409,494 chars, fb83cc5a0268)
Audit after v7.100z: 373 lines measured, flagged formalise 43 (was 46); the FEM panel is two panels at 0.71 and 0.72 column-page; the three
panels above 0.85 are Network MDM 0.92, Counted-road traffic 0.90, Carrier gain 0.87, each below one page. The re-formed count Note, SO2
Gauge and the four Autumn-2025 lines no longer appear in the flagged list (prose_words under 40).

### AV.1 patch_v7100aa.py -- six lines whose full text was in hand
Inventory (95 prose words -> set notation: the regulatory site as a singleton, the closed FRMs with their intervals, the SO2 analyser's
Pr(>= MDL) by year, the implication "2026 < MDL at both sites => no SO2 contrast across tau"). Window mean (47 -> the design as a conjunction
of filters and the five estimates). The window-mean conclusion (48 -> one implication with three negations and the two statement
statuses). Regulatory standing (70 -> "NAAQS comparison <= FRM/FEM record; sites = 1; sensors do-not-prove standing; T640 proves standing
and is matched by its placebo dates; actionable form; record 3 -> 1"). Count-side separability Oath (82, mine -> intervals, the not-ni-0
lags, the sign of rho_LB(3), the pending set). Multiprocess test (42 -> the two factorisations, the steady-state indistinguishability as an
implication, separability as a reverse implication from an intervention, the daily BF windows, "tau does not propagate through B -> I").
Numbers unchanged throughout; the Louisville-arc multiprocess dlw (52 prose words) is left for the turn in which its text is pasted, since
its rev-7 wording was TL's hand edit.

### AV.2 Still owed from the queue (text not in hand)
Placebo dates L1537 (172), Delta-t L279 (98), Trend-not-step L1540 (83), Not-proportional L885 (70), Pre-history L1539 (62), Route choice
L273 (59), Refit sensitivity L881 (54), Trend-without-step conclusion L1542 (54), Louisville-arc L1492 (52), AERMET-lite L1515 (51),
Pigeonholes L1253 (47), Kernel v0.1 L880 (46), Assignment L274 (44), Power map L1488 (47). Paste the Network-MDM panel (L1485--1497) and the
Carrier-gain panel (L268--281) whole and both panels are done in one patch, which also takes them under 0.85.

### AV.3 Rule of record for the relation form (so the next chat need not re-derive it)
Domain key phrases in words; the copula and every finite verb as a relation symbol; and/or/not/therefore/implies/iff as wedge, vee, neg,
therefore, Rightarrow, Leftrightarrow; "A is evidence for B" as A vdash B, "A does not establish B" as A nvdash B; quantifier words as
forall, exists, n of N; every hedge as the quantity that licenses it (Pr, BF, interval, +-se); one relation per dl; sources in the dlw second
argument; the Reading paragraph is the one prose object of a panel and is written as a periodic sentence. Acceptance: hh_tex_prose_audit.py
prose_words < 40 or ratio < 2 on the line; derivation est_pages < 0.85.
## AW. Two panels to relations; the Carrier-gain Reading rebuilt by TL's method (CEAR v1.0.23, 2026-10-14, Fable; TeX v7.100aa = e89d48c, 409,274 chars, 6c87537f1cb6)
TL's objection to "The carrier's side has a shape before it has a number": an LLM cadence standing where a legal-brief period should be --
kernel first, limbs as subordinate clauses, qualifications spent before the main verb, one period. The objection generalises: every full
sentence I write is to pass that deconstruction -> reconstruction before it enters the TeX, and the audit's prose_words is only the first
filter; the second is the sentence form itself.

### AW.1 The Reading, rebuilt
Kernel: the carrier's gain is determined up to (Delta t, Delta sigma) and not yet in dollars. Limbs (the three roles the connector plays, each
with its bound or its gap): utility difference whose reliability term the rail-crossing record bounds below $2.4 a trip; assignment whose
diversion share no counter in the present network identifies, both approaches merging before the first; drayage cycle in which any plausible
Delta t returns a few per cent of a 235-minute turn against thirty for the gate wait. Second premise: the two inputs that would close the first
two are the two the residents' side also lacks (a connector count, the fleet's age). Consequents: the gain is determined up to the pair; the
routing-service measurement dates nothing until its geometry passes audit. One period carries all of it, "because ... and because ... , the
gain is ... , and the measurement ...". A closing period of one subject and one verb: the gate, not the road, holds the minutes and the idle
grams; AB 2650 is the case in which that arithmetic went unread. No copula-as-metaphor, no a-priori gloss, no cliche.

### AW.2 Thirteen lines to relations (patch_v7100ab.py)
Carrier gain (L273--280): Route choice, Assignment, Cycle, Idle exhaust, AB 2650, Alignment, Delta t, closing dl -- set length 4,266 -> about
3,425 characters (0.70 page). Network MDM (L1489, 1490, 1492, 1494, 1496): Power, Power map, L|B, Louisville arc (TL's hand-edited rev 7,
now also in relation form since the instruction covers every panel line), kappa_I -- 4,210 -> about 3,300 (0.67 page). Both panels leave
the overflow-risk list; Counted-road traffic (0.90, L877--892) is the last panel above 0.85 and its lines (Not-proportional 70, Refit
sensitivity 54, Kernel v0.1 46, Identifying restriction 40) are the next paste. Numbers unchanged on every line; the substitutions are
copula -> relation symbol (=, in, subset, ->, =>), "not ... but ..." -> conjunction with a negated disjunct, "is identified nowhere" ->
"unidentified", "because" -> premise line, "the opposite sign to a drain" -> "drain => coupling down => not-drain".

### AW.3 The two-filter rule, written once
Filter 1 (panel lines): hh_tex_prose_audit.py prose_words < 40 or ratio < 2. Filter 2 (any full sentence -- Reading paragraphs, captions,
goal bars, lead-ins): the sentence is first reduced to its kernel (one subject, one verb, the quantity or relation it asserts), its
qualifications listed as limbs with the later paragraph that will spend each one, then rebuilt as one periodic sentence with the limbs in
front of the kernel and a second short period only where the first would exceed about eighty words. A sentence that cannot be so rebuilt is
either two relations (go to filter 1) or a hedge without a quantity (strike it). LLM markers that fail filter 2 on sight: an abstract noun
as grammatical subject with a copula and a second abstract noun ("X has a shape before it has a number"), a triad of parallel abstractions,
"not X but Y" without the quantity that separates them, any "a priori".
## AX. Readings audited as arguments, not expositions (CEAR v1.0.23, 2026-10-14, Fable; TeX v7.100ab = 1313ff4, 409,023 chars, a1bdf21cee29)
TL: every "Reading." paragraph is to be audited -- flat exposition, or a deconstruction -> reconstruction with a point to make and, as bonus,
something a later paragraph spends; the paragraphs are to be worked dialectically, unnesting what the panel lines already carry and keeping
the wrappers that pay off. Have the Readings been kept current with the READING_NOTES? Partly: AD/AE/AF/AG/AH entered 8.1, 8.3, 8.4.5 and
the wind audit in v7.100p--u (each one period), and this week's AN--AW entered as panel lines and captions; the Readings that predate the
rule (the weather/placebo Reading TL quotes, the Counted-road Reading) were not re-read against the notes. From this turn the Readings
are re-read whenever a note lands in their panel.

### AX.1 The weather/placebo Reading, worked
Flat form (TL's quote): six sentences, four of them "The X is/does Y." and a figure pointer as the last; connectives per sentence 0.33;
no kernel in the final position. Dialectic: what does the panel assert that the lines do not? Lines: weather ordinary; |m_s| <= 0.1; window
mean unchanged; 2026 port-sector hours < 2025 on every instrument; placebo dates of either sign; met-equivalence found ctrl25 odd. Kernel:
the design measures the comparison year, not the opening. Unnested: the one-minute wind sentence and the 3 -> 1 network sentence are not
limbs of that kernel; the first is the kernel of its own panel, the second is the reason the FEM check is one site -- kept, as a second
short period, with that reason stated. Payoff (bonus): the pre-opening window and summer 2024, which the count side now carries beside
ctrl25 (hh_window_bayes_v1), are the instruments that decide which year is odd, not a further test at tau -- this is where AT.4/AU.1's
"approach-road rise predates tau" is spent later. Rebuilt: one period of three because-clauses in front of the kernel and the so-that
payoff, then one period for the two unnested facts and the figure pointer.

### AX.2 The Counted-road Reading, worked
Twelve sentences, mostly declaratives, two of them the kernel's halves ("the coefficients are exonerated and the surface-layer inputs
indicted"; "whatever moved receptor PM2.5 after 15 July, it was not the change in heavy-vehicle volume"). Kernel chosen: the second,
because S4's status hangs on it. Limbs, in order: the kernel found its signal and its own error; the regulatory refit halves the kernel's
range and leaves the data's forty times wider; Bound II reaches |Delta_s| <= 0.07 against delta_s of 0.17--0.81; Louisville is 2--9 percent of
the dose; the shape test (flat-to-rising in U, flat in k); bearing collinearity. Payoff: the connector-side dose is the one term left; S4
keeps its status; the Zimmerman--Ver Hoef twin (p. 269; pp. 25--26, 118) is the same rule at the same place, with the connector in place
of the covers. Rebuilt as three periods (the first two over eighty words would otherwise fuse), the data caveat (854 hours; hh no pre26)
kept as the closing short period because a caveat is not a limb.

### AX.3 Tooling: hh_reading_dialectic.py v0.1
For every line beginning \lead{Reading.}: sentences; mean words; flat_share (sentences opening on a determiner or bare noun phrase, under
30 words, with no subordinator); connectives (because, since-not-followed-by-a-year, so, therefore, hence, while, although, whereas,
which is why, =>); payoff refs in the final sentence; pointer_tail (a final "Figures N draw ..." sentence). Flags: flat (flat_share >= 0.5
and connectives per sentence <= 0.4), no-kernel (final sentence with neither connective nor reference), pointer-tail. Selftest: TL's quoted
paragraph -> flat_share 0.67, flags flat;pointer-tail; the rebuilt one -> connectives 3+, a reference in the final sentence, no flag.
Output met/tex_reading_dialectic_v1.csv, ranked; the Readings it ranks worst are the next to be worked, each against the notes that
have landed in its panel since it was written.

### AX.4 Counted-road panel to relations (patch_v7100ac.py)
Kernel v0.1 (46 prose words), Refit sensitivity (54), Identifying restriction (40), Not-proportional (70) as relations; panel 4,412 -> about
4,130 set characters (0.84 page). Numbers unchanged.
## AY. The counter-proposal accepted: the Readings are judged one by one, from a dump, not from metrics (CEAR v1.0.23, 2026-10-14, Fable; main 61c0832, v7.100ac)
TL: parse every Reading, judge each, write the patch from the judgement; and on each LLM-speak word ask whether it serves a specific
contextual purpose or is filler a synonym or restructuring would replace. Accepted. The metric tool is the index, not the judge.

### AY.1 hh_reading_dialectic.py v0.2
v0.1 (not mine) failed its own selftest and found five Readings because it keyed on \lead{Reading.} alone. v0.2: raw docstring; detection
widened to \lead{Reading...}, \paragraph{Reading...}, \textbf{Reading...}, bare "Reading." paragraphs and dl/dlw lines carrying
\textsc{Reading.}; "so"/"and so" counted as connectives; flat = a third of sentences bare declaratives with connectives under one per
three sentences; "overlong" above 60 words per sentence (L893 at 81 and L1570 at 64 are periods run together, not one period); an
LLM-speak lexicon (TL's ban list -- register, close, ledger, carry, say, matter, name -- plus shape, a priori, importantly, crucially,
notably, robust, nuanced, landscape, delve, underscore, highlight, leverage, holistic, testament, navigate, tapestry, pivotal, seamless,
comprehensive, multifaceted, at its core, it is worth noting, serves as, speaks to) printed hit by hit with its sentence; and
met/tex_readings_dump_v1.md, every Reading in full with its line number. Selftest: the flat six-sentence Reading is flagged flat and
pointer-tail with two lexicon hits ("Importantly", "carries"); the periodic rewrite passes clean.

### AY.2 The judgement pass, how it runs
TL attaches met/tex_readings_dump_v1.md. For each Reading: (i) kernel named in one line; (ii) limbs listed, each with the paragraph that
spends it; (iii) every lexicon hit ruled on -- kept with the reason it is the exact word (e.g. "register" as the AQS register of
monitors), or replaced (synonym) or dissolved (restructuring); (iv) the rebuilt period(s); (v) the patch line anchored on the Reading's
opening. The rulings are recorded in READING_NOTES so the same word is not re-litigated in the next chat. Readings under 60 words per
sentence with a kernel and a payoff and no hits are left alone and said so.

### AY.3 Already judged this chat (for the record)
L282 Carrier gain: "has a shape before it has a number" dissolved (AW.1). L1541 Autumn 2025: a panel line, not a Reading; relations (AU).
## AZ. The judgement pass: six Readings read, four changed, every lexicon hit ruled (CEAR v1.0.23, 2026-10-14, Fable; main 361a45c, TeX v7.100ac)
Source: met/tex_readings_dump_v1.md (hh_reading_dialectic.py v0.2). TL's two additions to the rule: variation for its own sake is a human
value, so a stale shape is first asked whether a point can be flushed out by rearranging it; failing that, a modifier left or right that a
later paragraph resonates with -- even a sentimental one -- is a legitimate repair.

### AZ.1 Rulings, paragraph by paragraph
L217 -- not a Reading: a table row of the SIGNPOST key (cells joined by &). False positive; v0.2.1 excludes table rows. Untouched.
L282 (Carrier gain, rebuilt AW) -- metric says flat/no-kernel because its connectives open the sentence and its last period carries no
reference; judged: a period with kernel and limbs plus a closing period. Kept. It is the one "Because ..., and because ..., [kernel]"
opening allowed to stand, since L893 and L1570 had the same opening and three of a kind is the stale shape TL means.
L893 (Counted-road) -- five sentences averaging 81 words: three periods run into one another. Rebuilt in six sentences of four shapes:
subject-verb narrative (the kernel found, found, still leaves); the kernel as a colon sentence ("therefore a scale-dependent summary and not
a property of the trucks: exonerated, indicted, same place"); a four-word sentence ("Three facts rule out volume as the mover.") opening a
semicolon list; a "therefore" consequent; the twin as a dash-set sentence ending on a resonant modifier ("with the connector standing where
the covers stood"); the data note. Lexicon hit "carries one twentieth of I-516's heavy count": a road carries traffic -- literal, exact,
kept. Mean 56 words per sentence.
L1485 (Extract) -- two sentences, the second a bare pointer, and the Bayes-factor result of AT.4 absent. Rebuilt in two: the first turns on a
dash ("yet the Bayes factors place that rise above both prior years and not above the eleven weeks before the opening") and ends on the
modifier "the connector inherited a rise it did not start", which the 8.2 panel's "approach-road rise predates tau" later spends; the
second folds the 2011 baseline, the three comparisons and the speed/direction null into one period ending "moves that status".
L1501 (Network MDM) -- seven sentences, 40 words each, kernel in the first, payoff in the last: holds. Two lexicon hits ruled: "the counts
carry no power along it" -> "along it the counts are powerless" (the verb was the ban-list "carry" as metaphor; the adjective is pithier
and inverts the clause for variation); "the kernel carries no sink" -> "the kernel omits the sink" (the fact is an omitted term; "omits"
is the exact verb). Nothing else touched.
L1570 (FEM/weather) -- three sentences averaging 64 words, the third a figure pointer, opening on the third "Because" of the section.
Rebuilt to open on the finding as a six-word sentence ("The design measures the comparison year, not the opening."), then the three premises
as a semicolon series resolving into the baseline consequent; the figure pointer moved inward with the wind-panel clause; the paragraph now
closes on the modifier "the regulatory eye on the west side has narrowed since 2012 from three sites to one", a sentimental figure that the
§58.10 request later spends. Lexicon hit "the two baselines the count side now carries beside ctrl25" -> "now reads beside ctrl25" ("reads"
is what the count side does with a baseline; "carries" was filler).

### AZ.2 Word rulings carried forward (not to be re-litigated)
carry/carries: kept when the subject is a road or a vehicle (literal load); replaced when the subject is an argument, a count, a kernel or a
table (metaphor). register: kept only as the AQS register of monitors. say/says: never for a table or figure ("the table says" -> the table's
relation stated). name/names: kept as the residents naming a street (a speech act that is the point); replaced as "the inventory names a
source" -> "identifies". shape/a priori/importantly/notably: struck on sight. "not X but Y": allowed when the quantity separating X from Y is
in the sentence.

### AZ.3 Open
Attach the next dump after v7.100ad to confirm L893 and L1570 leave the overlong list; the section's other prose paragraphs (213 measured by
hh_tex_prose_audit.py, the \lead{...} paragraphs that are not Readings among them) are the next judgement pass, in the same form.
