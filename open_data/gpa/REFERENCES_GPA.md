# open_data/gpa -- Georgia Ports Authority 'By the Numbers' tables, CSV'd 2026-10-11 (CEAR v1.0.16)
All files transcribed from one-page PDFs TL downloaded from https://gaports.com/sales/by-the-numbers/ on 2026-10-11. Column sums were
checked against GPA's printed totals; the monthly TEU file differs from GPA's printed annual total by <= 3 TEU in 2019 and 2026 (GPA's own
rounding). GPA fiscal year runs July-June (FY26 = 2025-07-01..2026-06-30).

| file | content | source PDF |
|---|---|---|
| gpa_savannah_monthly_teu_2003_2026.csv | monthly TEU, all Savannah terminals, 2003-01..2026-09; import/export x full/empty 2021-01..2026-09 | Monthly TEU Throughput (September 2026), 6 pp. |
| gpa_vessel_calls_fy2022_2026.csv | vessel calls by terminal (Garden City, Ocean Terminal), Savannah, Brunswick, GPA, FY22-FY26 | Total Annual Vessel Calls for Fiscal Years, Savannah; Savannah & Brunswick |
| gpa_tonnage_container_fy2022_2026.csv | short tons by class (Savannah+Brunswick) and Savannah TEU imports/exports, FY22-FY26 | Total Annual Tonnage; Total Annual Container Trade |
| gpa_savannah_commodity_tradelane_fy2022_2026.csv | top-10 commodity groups and trade lanes, imports and exports, loaded TEU (PIERS), FY22-FY26 | Five Year History for Top 10 Commodity Groups / Trade Lanes, Import / Export |

## APA 7 references
Georgia Ports Authority. (2026a). *Port of Savannah: TEU total for all terminals, monthly throughput, September 2026* [Data table]. GPA Market Intelligence. https://gaports.com/sales/by-the-numbers/

Georgia Ports Authority. (2026b). *Port of Savannah: Total annual vessel calls for fiscal years 2022 through 2026* [Data table]. GPA Market Intelligence. https://gaports.com/sales/by-the-numbers/

Georgia Ports Authority. (2026c). *Port of Savannah & Brunswick: Total annual vessel calls for fiscal years 2022 through 2026* [Data table]. GPA Market Intelligence. https://gaports.com/sales/by-the-numbers/

Georgia Ports Authority. (2026d). *Port of Savannah & Brunswick: Total annual tonnage for fiscal years 2022 through 2026* [Data table]. GPA Market Intelligence. https://gaports.com/sales/by-the-numbers/

Georgia Ports Authority. (2026e). *Port of Savannah: Total annual container trade for fiscal years 2022 through 2026* [Data table]. GPA Market Intelligence. https://gaports.com/sales/by-the-numbers/

Georgia Ports Authority. (2026f). *Port of Savannah: Five year history for top 10 commodity groups for imports via Savannah (fiscal year)* [Data table]. GPA Market Intelligence. https://gaports.com/sales/by-the-numbers/

Georgia Ports Authority. (2026g). *Port of Savannah: Five year history for top 10 commodity groups for exports via Savannah (fiscal year)* [Data table]. GPA Market Intelligence. https://gaports.com/sales/by-the-numbers/

Georgia Ports Authority. (2026h). *Port of Savannah: Five year history for top 10 trade lanes for imports via Savannah (fiscal year)* [Data table]. GPA Market Intelligence. https://gaports.com/sales/by-the-numbers/

Georgia Ports Authority. (2026i). *Port of Savannah: Five year history for top 10 trade lanes for exports via Savannah (fiscal year)* [Data table]. GPA Market Intelligence. https://gaports.com/sales/by-the-numbers/

Georgia Ports Authority. (2026j, July 7; revised 2026, August 24). *Savannah's Brampton Road Connector opens July 15* [Press release]. https://gaports.com/press-releases/savannahs-brampton-road-connector-opens-july-16/

Kingston, J. (2026, July 10). Savannah opens last piece in project to ease port truck traffic. *FreightWaves*. https://www.freightwaves.com/news/savannah-opens-last-piece-in-project-to-ease-port-truck-traffic

Smith, L. (2026, September 29). Port of Savannah renovations nears completion, prepares city for growth. *WSAV-TV*. https://www.wsav.com/news/local-news/georgia-news/port-of-savannah-renovations-nears-completion-prepares-city-for-growth/

Chatham County-Savannah Metropolitan Planning Commission. (2026). *Coastal Region Metropolitan Planning Organization FY 2027-2030 Transportation Improvement Program* (Revised draft for public review, V1). CORE MPO. https://www.thempc.org/docs/lit/CoreMpo/Latest/2026/FY%202027%20-%202030%20TIP%20Revised%20Draft%20for%20Public%20Review%20-%20V1.pdf

Georgia Department of Transportation. (2021, December 9). *State Transportation Board meeting* [Meeting packet; January 2022 letting list]. https://www.dot.ga.gov/AboutGeorgia/Board/Board%20Meeting%20Documents/December2021-BoardMeeting.pdf

## Readings that the vessel tables settle (for v7.78)
- Ocean Terminal vessel calls: 504 (FY22), 451 (FY23), 251 (FY24), 101 (FY25), 158 (FY26). The renovation closure of the wharf 1.5 km from Hudson Hill
  removed four fifths of its calls between FY22 and FY25; the lay berth (2025-09-11) is the FY26 uptick. This is the vessel-side series to set
  beside the SO2 p99 collapse at AQS 1002 (share of hours >= MDL 24% -> 15% -> 2%, 2024-2026).
- Garden City calls rose 1,222 -> 1,667 (+36%) while the average container vessel grew from <7,000 to >7,800 TEU; the terminal-side dose rose.
- Monthly TEU 2025-07..2026-09 against the same months a year earlier: 0.98, 1.09, 1.08, 0.92, 0.93, 0.99, 1.09, 0.93, 0.93, 0.86, 1.02, 1.18, 1.06,
  0.99, 1.04 -- no step at either 2025-09 or 2026-07; FY26 total 5.67M TEU, 0.6% below FY25.
