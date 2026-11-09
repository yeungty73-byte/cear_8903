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
