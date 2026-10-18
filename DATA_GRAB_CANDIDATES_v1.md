# DATA_GRAB_CANDIDATES_v1 -- free or free-to-limit sources not yet tapped, and what each substitutes for (2026-10-18)

| Source | Access | What it gives | Substitutes for | Cost to us |
|---|---|---|---|---|
| NOAA / BOEM MarineCadastre AIS (NAIS) | Free bulk daily nationwide CSV from 2015; AccessAIS clip tool (ordering offline at times) | Every large-vessel position, type, draft, speed; container-vessel arrivals and dwell at Garden City berths by day and hour | Gate volume proxy: vessel calls and berth dwell lead truck moves by 0-3 days; gives the daily rhythm GPA's monthly series lacks | A clip around the Savannah River reach; tens of GB per year nationally, a few hundred MB clipped |
| BTS Port Performance Freight Statistics | Free; Jan 2025 to present monthly | Containership and tanker average and median berthing time and call counts by port | Independent check of the AIS-derived calls; Savannah is a top-25 port in the programme | Download |
| GPA Terminal KPIs page and monthly releases (gaports.com) | Public; dashboard is script-rendered, releases are text | Turn-time definition (gate-in to gate-out); monthly TEU; gate-move facts quoted in releases (July 2026: about 80 per cent dual moves) | The definitions R002588 asks for; monthly volume already in met/vessel_* and the TEU series 2003-2026 | Scrape the releases; ask GPA for the dashboard export (R002587 reply) |
| Google Maps Routes / Distance Matrix (key on hand, free credit) | Free tier, metered | Live and typical travel times, connector against SR 21 / SR 307 / residential paths, by hour and weekday | The route-time cost in the route-share model (met/route_times_v1 is static OSM); traffic-aware times are the choice-model regressor | A few thousand calls; sample hours, not every hour |
| OpenRouteService (key on hand) | Free tier, 2,000 requests per day | Alternative routes and isochrones for heavy-vehicle profile | Choice set for the route-share model | Free |
| FHWA FAF5 and Census CFS | Free | County-to-county freight tonnage and value by mode; truck flows | Exogenous demand term for the route model; origin-destination structure | Download |
| HPMS / TMAS (in repo) and GDOT TADA (in repo) | Already pulled | Counts, classification | The route-share model's dependent variable | None |
| TEMPO weekday-weekend by tract (sat_tempo in repo) joined to the Lane block shares | Already in repo | Demetillo's design on our grid | Diesel-disparity statement without GPA | Compute |
| ga511 incident days (in repo) | Already pulled | Closures and incidents on the corridors | Natural experiments for rerouting | Compute |
| EPA SmartWay carrier data | Free | Carrier fleet class shares | Prior on heavy-class composition | Download |
| RITIS / NPMRDS | Requires agency sponsorship | Probe speeds by TMC segment | Would replace Google times | Pending, unlikely |

Order: AIS clip for the Savannah reach (plan reviewed before download, directive 21) -> BTS berthing series -> Google Routes sampled
times for the choice set -> route-share model rule -> run. None of these is gate data; the GPA monthly series stays worth the reply.
