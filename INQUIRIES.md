# Information requests — what we need, from whom, status

Rule: anything not confirmed by a source or a person stays marked UNKNOWN in the code and the plan. No placeholders are
treated as facts (e.g. `PORT` coordinates in `hh_hourly_join.py` are flagged APPROXIMATE until verified).

| # | Need | Why | Source / channel | Owner | Status |
|---|---|---|---|---|---|
| 1 | CEAR PurpleAir **collocation data/coefficients at L&A** | Defensible local calibration (EPA correction reads ~2 µg/m³ low; Hudson-only fit n=69, one season) | Kait / Russ | Tim | to ask |
| 2 | Sensor metadata: exact coordinates, mounting height, install/maintenance dates, **Hudson Hill #4 outage (Sep 2025–Jun 2026) reason**, Woodville #1 status after 1 Oct 2026 | Coverage gaps, siting effects | Kait / Russ | Tim | to ask |
| 3 | Other HH/CEAR sensors (esp. **West Savannah**), private sensor read keys | West Savannah has no public sensor | Kait / Russ | Tim | to ask |
| 4 | **Neighbourhood boundaries as HH defines them** (Hudson Hill, West Savannah, Woodville, Ogeecheeton) | Receptor areas for every model | HH (via Kait); SAGIS open data as a cross-check only | Tim | to ask; SAGIS to download |
| 5 | Local event log: fires, burns, fireworks, construction, detours, truck staging, dates of community complaints | Classify outlier days; concurrent changes | HH / Kait | Tim | to ask |
| 6 | **2026 reference PM2.5 at L&A** (hourly/daily) | AQS file ends Dec 2025 → no 2026 drift/calibration check | GA EPD Ambient Monitoring (airgeorgia.org); AirNow API (test how far back it serves) | Tim | to request / test |
| 7 | Hourly vehicle-class counts, Chatham stations, 2024 → now | Truck vs non-truck by hour | GDOT Office of Transportation Data (Eric Conklin, econklin@dot.ga.gov) | Tim | draft sent? |
| 8 | Truck and all-vehicle speeds/travel times on NHS segments | Route choice before/after connector | NPMRDS (Research DSA + RITIS account submitted 2 Oct 2026) | Tim | pending; follow up npmrds@ritis.org if no reply by 6 Oct |
| 9 | **Gate transactions by gate and hour**, 2025-01 → now; gate coordinates | Port truck activity; source locations | GPA Open Records portal; csv@gaports.com | Tim | to request |
| 10 | Brampton Road Connector alignment and opening-day traffic data | Source geometry; first-week counts | GDOT (project contact); GDOT GIS | Tim | to find |
| 11 | Daily smoke flags for event days | Event classification | NOAA HMS smoke polygons (`hms_smoke.py`) | script | ready to run |
| 12 | Upper-air soundings for AERMET | Boundary-layer inputs for AERMOD/RLINE | NWS upper-air sites KCHS (Charleston) and KJAX (Jacksonville) via NCEI; **which is representative — ask a meteorologist / follow AERMET guidance** | Tim | to decide |
| 13 | AERMOD (with RLINE), AERMET, AERMAP executables and terrain DEM | Source–receptor coefficients | EPA SCRAM; USGS 3DEP | Tim | to download |
| 14 | Truck emission rates by speed/age | Emission term with units | EPA MOVES (fleet age distribution for drayage — ask GPA / CORE MPO) | Tim | to scope |

## Draft — message to Kait and Russ

> Hi Kait and Russ — quick data asks for the CEAR / HH analysis around the Brampton Road Connector (opened 15 July 2026).
> We're working from the public PurpleAir feed for Ogeecheeton-02 (55353), Hudson Hill Monitor #4 (177899), Woodville
> Monitor #1 (176259) and Tybee (203179).
> 1. Do you have the collocation data or fitted correction from the PurpleAir units run next to the GA EPD L&A monitor?
>    The EPA US-wide correction reads ~2 µg/m³ below L&A here, and we'd rather use your collocation than our own fit.
> 2. Hudson Hill #4 has no data from Sep 2025 to Jun 2026, and Woodville #1 last reported on 1 Oct. Do you know why
>    (power, maintenance, relocation)? Any install/maintenance log and mounting heights would help.
> 3. Is there a sensor in West Savannah, or other HH sensors that are private? If private, could the owners share read keys?
> 4. Could HH share the neighbourhood boundaries they use for Hudson Hill, West Savannah, Woodville and Ogeecheeton?
> 5. Are there local events we should know about — fires/burns, construction, detours, truck staging — especially around
>    1–3 Jun 2025, 22 and 25 Mar 2026, 23–26 Apr 2026, 28 Dec 2025 and 2 Jan 2026 (days with unusual PM2.5 spikes)?
> Thanks — Tim

## Draft — GA EPD Ambient Monitoring (find the current contact on airgeorgia.org)

> Subject: Request for 2026 PM2.5 data, Savannah-L&A (AQS 13-051-1002)
> I'm a Georgia Tech graduate researcher working with the CEAR Hub and Harambee House / CFEJ on air quality in west
> Savannah. Could you share hourly (or daily) PM2.5 for Savannah-L&A for January 2026 to date, including method/POC, and
> note any planned QA changes before AQS certification? We'd use it to check community PurpleAir sensors against the
> reference monitor. Thank you, Tim Leung

## Draft — GPA Open Records request

> Records requested: (1) hourly truck gate transaction counts by gate at Garden City Terminal, 1 January 2025 to the
> present; (2) the locations (address or coordinates) of each truck gate; (3) any internal or published counts of trucks
> using the Brampton Road Connector since 15 July 2026. Electronic format (CSV/Excel) preferred. Purpose: academic
> research (Georgia Tech) on port truck routing and air quality in adjacent neighbourhoods.
