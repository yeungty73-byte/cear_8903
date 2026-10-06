## Addendum 2026-10-06 (to be merged into DATA_REQUESTS.md; written as a separate file because the connector returned the SHA of DATA_REQUESTS.md without its body)

### Status lines
2026-10-06 11:31 ET (10:31 CST)  GDOT OTD (S. Holland): TADA (gdottrafficdata.drakewell.com/publicmultinodemap.asp) is the current official application and serves hourly vehicle-classification data for every counted location; GEOCOUNTS no longer used; the 2009 Local Government Manual contacts are obsolete (econklin@ bounce explained); scraping is auto-blocked -> export manually through the UI, never by script.
2026-10-06 13:08 ET (12:08 CST)  Tim -> OTD: CSV from the asp lacks (1) classification split, (2) hourly/minute timestamps per location, (3) stations on the connector; asked for route-choice anecdotes.
2026-10-06 14:57 ET (13:57 CST)  GDOT OTD: hourly classification IS available in TADA (per-station view); NO count station on the Brampton Road Connector; route-choice questions -> MPO or local contacts.
Consequence: request #1 moves from "engaged" to "data obtainable now (manual export)". The connector-side dose term cannot come from GDOT; it depends on GPA R002587 (gate counts) or NPMRDS (academic path, faculty letter pending). Next request to file: CORE MPO (Coastal Region MPO, thempc.org) -- its 2014 Freight Advisory Committee listed "Brampton Road route to I-516" as a Main Port Authority Route bottleneck (Freight Needs Assessment, Dec 2015, Table 4-15, p. 4-19).
Open on 2026-10-07 clock: GPA R002587-100226 (gate counts), GA EPD.

### Exhibit register, continued
| Exh. | Date/time (ET) | From -> To | Subject | Offered to prove | Not offered to prove |
|---|---|---|---|---|---|
| E | 2026-10-06 14:57 ET (13:57 CST) | S. Holland (GDOT OTD) -> T. Leung; cc K. Morano | RE: Research access to Chatham County vehicle-classification counts (TADA / GEOCOUNTS) | that TADA serves hourly classification data; that no GDOT count station exists on the Brampton Road Connector; that OTD directs route-choice questions to the MPO; thread contains the 10-05 and 10-06 11:31 replies | anything about truck behaviour on the connector |

Authentication: Message-ID <PH7PR09MB11992E9156F97C2FB354292888A952@PH7PR09MB11992.namprd09.prod.outlook.com>; Date header Tue, 6 Oct 2026 18:57:45 +0000; 179,762 bytes; SHA-256 657e0c0f0441cbd4b5592837ca2f542a3fbfaa687b29dd82e0478d9fe5c4f823 of the .eml as attached on 2026-10-06. A re-export from Outlook changes the hash; the attached copy is the one of record.

### TADA export protocol (manual, per OTD's scraping notice)
1. Open TADA; left pane -> Site Data -> Help document (read once).
2. Search Chatham County; select each station on SR 307, SR 21, SR 17/Jimmy DeLoach, I-516, SR 25/US 17; record station ID and coordinates.
3. Per station: hourly classification report, 2024-01-01 to present; export CSV; name hourly_class_<stationID>_<from>_<to>.csv; drop into Dropbox mirror /gdot_tada/ and log station ID + byte size here.
4. No automated requests. Pace the exports by hand; the vendor blocks detected scraping.
