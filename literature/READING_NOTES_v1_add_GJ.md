## READING_NOTES GJ -- 2026-10-20 (CEAR v1.0.32, turn 13) -- Consensus search: port-receptor PM2.5 studies that use the design we need, and Bayesian EJ exposure models

Tooling. Consensus (Semantic Scholar / OpenAlex / PubMed index) is now a connector; two searches this turn, ten records each, abstracts
read in full. Titles below are the database's records (authors, year, journal verified by the index); DOIs are not exposed on this tier,
so hh_ref_verify fills them (W1, W4). Records are listed in the addendum for Gemini and TL to fetch.

A. Port receptor studies (query: ship hotelling at berth, PM2.5, port-adjacent monitor, wind-conditioned).
Q1 Kotrikla et al. (2025), J. Mar. Sci. Eng., Chios: calibrated PurpleAir sensors, ship call records, an event-based concentration
   enhancement %dC = PM during docking against the preceding 3 h background over 170 arrivals; downwind urban site +5.0 ug/m3 (48 per
   cent) under northerly winds in August, 6.1 per cent in winter, 1.7 ug/m3 (19 per cent) pooled; "wind direction and wind speed were the
   primary controls on %dC, whereas ship engine power and time at berth had limited influence." This is our hourly design (GF M2-M4) already
   published, with PurpleAir as the sensor -- implemented this turn as hh_ais_event_dc.py (METHOD GJ).
Q2 Donateo et al. (2014), Environ. Sci. Pollut. Res., Brindisi: high-resolution PM2.5 and particle number with wind direction; ship
   traffic 7.4 +- 0.5 per cent of PM2.5, 9.3 per cent with harbour activities; 26-39 per cent of particle number. The benchmark our 0.29
   local share has to be read against: ships are a third or less of the local share at a port-city receptor.
Q3 Toscano et al. (2022), Atmos. Environ., Naples: receptor at 20 m height, AIS calendars of ship activity, radial dock sectors and the
   conditional bivariate probability function; passenger ships drive NOx and SO2, "limited impact on PM10 and PM2.5", PM dominated by
   sources external to the port. Method to borrow: the CBPF on hourly PM at 1002 with the terminal as a sector.
Q4 Tseng et al. (2024), Environ. Pollut., Kaohsiung: chemical fingerprints plus CALPUFF; main engines 2.9-5.3 per cent and auxiliary
   engines 3.8-8.3 per cent of urban PM2.5; sea breeze carries the port plume into the city in the afternoon.
Q5 Gagic et al. (2022), Atmosphere, Kotor: four low-cost PM sensors at 10-min resolution for 27 days; "a significant correlation between
   daily average PM concentrations and cruise ships' daily estimated PM emission was not found. As a result, higher temporal resolution
   demonstrated a stronger correlation." This is GF M4 in one sentence, from an independent site.
Q6 Xu et al. (2018), Sci. Total Environ.: port-industrial site 51.9 ug/m3 PM2.5 against the urban site; PMF with V, Mn, Ba as the ship
   markers; CPF places ship and port sources in NE/E/SSE sectors. Q7 Sorte et al. (2019), Sci. Total Environ., Leixoes: C-PORT scenarios;
   land-based port sources about 80 per cent of PM10, docked ships 55-73 per cent of NOx -- the truck-versus-ship split for PM goes to the
   land side. Q8 Bendl et al. (2026), Atmos. Pollut. Res.: mobile PNC mapping in Rostock; PM2.5 nearly flat across micro-environments while
   PNC peaks at the ferry terminal -- PM2.5 is the wrong tracer for ship plumes at short range; PNC or BC is the right one.

B. Bayesian EJ exposure models (query: Bayesian hierarchical spatial, EJ disparities, near-port freight).
Q9 DeMarsh et al. (2026), J. Environ. Manage.: 802 low-cost sensors 2021-2023 in a Bayesian hierarchical spatio-temporal model at tract
   level; higher PM2.5 in tracts with more people of color, Hispanic residents in particular; spatial random effects along traffic
   corridors; disparities extend beyond AB 617 boundaries. The closest published analogue to our PurpleAir x census frame.
Q10 Greer et al. (2024), Environ. Sci. Technol., Port of Oakland: ocean-going vessels dominate PM2.5 intake; Black residents 2.2x and the
   lowest income quintile 1.9x exposed relative to the general population; truck electrification 3.5 per cent against OGV and harbour-craft
   measures 8.7-55 per cent. The policy-side comparator for Savannah.
Q11 Mooney et al. (2025), Health & Place: hierarchical Bayesian spatial Poisson on 665 tracts; a 10 per cent rise in low-income residents
   gives RR 1.47 [1.20, 1.81] for Superfund site counts. Q12 Nunez et al. (2024), Nat. Commun.: 1970-2010 emissions changes by sector with
   hierarchical nested models; income drives the size of the decline. Q13 Banzhaf, Ma & Timmins (2019), J. Econ. Perspect.: the four
   mechanisms (siting, coming to the nuisance, market coordination, discriminatory enforcement) -- the frame our siting-versus-move-in
   question (Mohai & Saha 2015, have) sits in. Q14 Zhu et al. (2026), Sustainability: freight EII concentrates along corridors and nodes and
   is driven by truck intensity and freight network location, unlike passenger EII.

What changes in the method from this reading: (1) the ship test is the event-based %dC on hourly PM with wind sector (Q1, Q5), coded;
(2) PM2.5 is retained as the EJ outcome but the ship tracer should be SO2 (have, hourly at 1002) and, where available, PNC or BC
(Q8, Q2); (3) the EJ model moves to a hierarchical spatio-temporal BB-first formulation at block-group level following Q9's structure.
