# DATA_REQUESTS.md — external data requests, CS 8903 / CEAR (Brampton Road Connector study)

Record of every outbound request, what it asks for, which admissible statement it unblocks, and the clock it runs on.
Dates are as sent (Eastern). Source: Outlook Sent Items / Inbox screenshots, 2026-10-02; .msg export was unavailable.

| # | Date sent | To | Subject / tracking | Asks | Unblocks | Clock / status (2026-10-03) |
|---|-----------|----|--------------------|------|----------|-----------------------------|
| 1 | 2026-10-02 16:46 ET | econklin@dot.ga.gov, openrecords@dot.ga.gov, OTDCustomerService@dot.ga.gov (cc K. Morano) | Research access to Chatham County vehicle-classification counts (TADA / GEOCOUNTS) | Hourly vehicle-classification counts, Jan 2024–present, for stations on SR 307 (Dean Forest Rd / Bourne Ave), SR 21, SR 17 / Jimmy DeLoach Pkwy, I-516, SR 25 / US 17; station list with coordinates; note that GEOCOUNTS/TADA station layer 404s; willingness to test the Rekor / Drakewell research access | S4 (route diversion), extension (d) traffic layer | Georgia Open Records Act: 3 business days to respond or give a timeline → **Wed 2026-10-07**. econklin@ address bounced (dead); the openrecords@ and OTD addresses carry the request. |
| 2 | 2026-10-02 (evening) | Georgia Ports Authority via GovQA | **R002587-100226** — Open Records Request, Garden City Terminal, 1 Jan 2025 → fulfilment | Aggregated truck gate-transaction counts by hour/day by gate; turn-time statistics (count, mean, median, percentiles, single/dual move); existing reports on routing, idling, wait, queueing, appointments, utilisation; existing materials on Brampton Road Connector use from 15 Jul 2026; terminal maps / GIS / gate drawings incl. Gate 3. Existing records only; no PII, carrier IDs, container-level, plates, GPS. Itemised estimate before fees > $25. | S4, S6, S11 (adoption curve), ℓ_C / ℓ_D costing | GPA acknowledgement 2026-10-02 21:50 ET: "allow up to three business days" → **Wed 2026-10-07**; otherwise GPA must provide a completion timeline. Track in GovQA "My Records Center". |
| 3 | 2026-10-02 (evening) | Georgia Ports Authority via GovQA | **R002588-100226** — Open Records Request, data dictionaries | Data dictionaries, methodological documentation, user guides, definitions for: gate transaction / gate move; turn time; single vs dual move; gate queue / wait time; truck appointment; truck idling; truck route / connector-use measures; time zone, aggregation interval, date range, summary type (mean / median / percentile). | Correct interpretation of #2; variable definitions for the traffic layer | Acknowledged 2026-10-02 21:52 ET; same 3-business-day clock → **Wed 2026-10-07**. |
| 4 | 2026-10-02 21:09 ET | askepd@gaepd.org | Request for 2026 PM2.5 … | 2026 PM2.5 reference-monitor data (Savannah L&A / Market St) to extend the calibration record | A4 (instrument stability), Table ref | No statutory clock stated in the ack; treat as Open Records → **Wed 2026-10-07**. Partly superseded: AirNow pull now gives 63–78 post26 reference days. |
| 5 | 2026-10-02 21:25 ET | Kait Morano, Russ Clark (CEAR) — attachment hh_hourly_v2.csv | "Data request to you this time ;)" | (1) collocation / fitted correction for PurpleAir vs GA EPD L&A; (2) cause of Hudson Hill #4 gap Sep 2025–Jun 2026 and Woodville #1 end 1 Oct (power, maintenance, relocation), install/maintenance log, mounting heights; (3) any West Savannah or private HH sensors and read keys; (4) HH neighbourhood boundaries for Hudson Hill, West Savannah, Woodville, Ogeecheeton; (5) local events — fires/burns, construction, detours, truck staging — around 1–3 Jun 2025, 22 & 25 Mar 2026, 23–26 Apr 2026, 28 Dec 2025, 2 Jan 2026 | A4; Hudson Hill pre-state (Table dlm); outlier days (Data §4); receptor geometry | Informal; no clock. |

Sensors named in #5 (public PurpleAir IDs): Ogeecheeton-02 (55353), Hudson Hill Monitor #4 (177899), Woodville Monitor #1 (176259), Tybee (203179).

## What arrives → which analysis runs

- #1 + #2: route-level truck speeds and gate counts → traffic layer Σ_r ω_{s,r}(m_t) H_{r,t}; splits δ_s into a routing-explained part and a residual; decides S4 and whether the Ogeecheeton four-week ramp (S11) is an adoption curve.
- #2 turn-time / queue series → ℓ_C, ℓ_D as measured truck-hours, not literature scenarios; S6 named-measure test.
- #3 → unit conventions before any of the above is coded.
- #4 → closes the remaining reference-side uncertainty on absolute PurpleAir levels (not needed for the within-sector DiD).
- #5 (2) → Hudson Hill pre-state; (4) → ω_s by neighbourhood polygon rather than sensor point; (5) → outlier-day exclusions in §4.

## Observed access failures (for the methods section, not for complaint)

- GDOT: TADA / GEOCOUNTS station layer returns 404; posted resource and .aspx pages largely offline; named-staff address (econklin@) bounces. The open-records and OTD generic addresses are the live channel.
- NPMRDS: licence terms make academic access impractical (per R. Clark); not pursued.
- Dropbox and Google Docs shared links are unreadable from the assistant's connectors; files are exchanged through the repo and chat attachments.

## Next check

2026-10-07 (Wed): all four formal clocks lapse. If no response or timeline, one follow-up per channel citing the reference numbers above; no escalation beyond that is planned.
