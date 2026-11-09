## READING_NOTES GF -- 2026-10-20 (CEAR v1.0.32, turn 8) -- Xiao, Wang, Luo & Yang (2023), Front. Mar. Sci. 10:1131948, read in full text

Why this one. It is the only paper in the new batch that puts Savannah in a table beside the other U.S. ports from the same MarineCadastre
files we stream, and its reference list carries verifiable DOIs for the DID and ECA literature our vessel-SO2 line needs.

Q1 p.5 Table 2 (defaults, from Kao et al. 2022): auxiliary engine power cargo ship 1,195 kW, tanker 2,179 kW, container ship 6,100 kW; main
   engine 4,540 / 7,055 / 32,082 kW; maximum speed 13 / 14 / 21 kn. Against Cheng 2024 (1,776 cargo, 1,985 tanker) the cargo auxiliary power
   differs by a factor 1.5 and the container value is five times either -- E1's fleet-average assumption has a literature spread of x1.5 to x5
   depending on whether 'cargo' in our frame is container ships (Garden City is a container terminal) or general cargo. Action: E1 gets a
   --aux-table switch (cheng | xiao) and the caption reports the verdict under both; if they differ, the class split (container vs general
   cargo by VesselType 70-79 sub-codes, p.4 Table 1) is the next patch.
Q2 p.8 Table 4: Savannah, Q1 2021 -- coastline 40 km, population 14 (x10^4), throughput 3,561,639 TEU, SO2 3.446 t, NOx 5.090 t, CO 0.534 t.
   Charleston 0.289 / 0.242 / 0.025 with 1.9 M TEU; Jacksonville 1.703 / 8.776 / 0.920. Savannah's in-port SO2 per TEU is twelve times
   Charleston's in this inventory; the authors note (p.11, limitations) that navigation status was not used, so hotelling time is folded
   into the port-area total. That is the figure our hotelling vessel-hours can decompose.
Q3 p.6 Table 3 fuel correction factors for SO2: HFO 2.7 per cent S 1.000; MGO 0.5 per cent 0.185; MGO 0.1 per cent 0.037. In the North
   American ECA (0.1 per cent) the SO2 factor is 27 times below HFO; this is the arithmetic behind the SO2 change-point analysis
   (so2_change_point_v1.csv) and the reason PM2.5, not SO2, is the hotelling tracer after 2015.
Q4 p.9: OLS R2 for SO2 0.193 against MGWR 0.421 across 30 ports; coastline length and population positive, container throughput negative
   (p.10 Table 6). For us this is a between-port result, not a within-port one; its value is the reminder that port-area emissions scale with
   berth length (coastline) rather than throughput -- more berths, more hotelling, whatever the boxes moved.
Q5 p.3: Zhou & Fan (2021) DID on fuel switching with wind direction, "the effect of increased SO2 concentration in the air of the port was
   particularly significant when the wind direction was downwind"; Zhang et al. (2019, ES&T) SO2 and PM2.5 components in Shanghai under
   the ship ECA; Wan et al. (2019) DID across three Chinese regions. These three are the published form of the design our tab:vesselso2
   wants: a downwind-conditioned change point.

DOIs copied from this paper's reference list (p.12-13), admissible under W1 because they are copied from a document in the repo:
Corbett et al. 2007 ES&T 10.1021/es071686z; Zhou & Fan 2021 Adv. Meteorology 10.1155/2021/6679682; Zhang et al. 2019 ES&T
10.1021/acs.est.9b03315; Wan et al. 2019 Mar. Pollut. Bull. 10.1016/j.marpolbul.2019.110506; Toscano et al. 2021 Ocean Eng.
10.1016/j.oceaneng.2021.109166; Chen et al. 2021 TR Part D 10.1016/j.trd.2021.103080; Fotheringham et al. 2017 AAAG
10.1080/24694452.2017.1352480; Kuittinen et al. 2020 ES&T 10.1021/acs.est.0c03627; Sofiev et al. 2018 Nat. Commun. 10.1038/s41467-017-02774-9.

Graph and radius did not run on the new PDFs this turn: hh_pdf2txt wrote its text files somewhere other than text_lit\repo\ (both the graph and the
radius reported 'no whole-text file matches'), and the cmd block below locates them before rerunning.
