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
