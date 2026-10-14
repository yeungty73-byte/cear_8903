# READING_QUEUE_v1.md -- CEAR v1.0.22, 2026-10-14. Built from the v4 lift tables (text_lit/graph/*_nodes_v4.csv, hh_reading_graph.py v0.4.1,
# seeded PageRank / global PageRank, grep_ok = df_pages <= 0.25). The queue is what the association layer says each book is about *near our
# seeds*, not what I would have guessed; page sets are the seeds' first_pages, which are where the extractor's radius starts.

## 1. Where the seed neighbourhoods live (lift > 1.2 among grep-eligible phrases; seeds first)
| shelf (tag) | seed phrases (lift) | association-found phrases (lift) | pages the seeds occupy | reads for |
|---|---|---|---|---|
| Zimmerman & Ver Hoef (stat85c) | haul road 15.4, measurement error 5.3, nugget effect 4.3, spatial confounding 3.9 | partial sill 1.39, sample semivariogram 1.14, random variables 1.12 | 25-26, 116, 231, 234 (haul road beyond p.269); 121, 134-135 (confounding); 44-48, 55-57 (nugget/measurement error) | 8.3 kernel, 8.5.1 confounding; pp.25-26 and 231-234 are the haul-road case's design and fit, not yet read |
| Seinfeld & Pandis (disp83i) | pasquill stability 14.9, gaussian plume 7.5, deposition velocity 5.8, sulfur dioxide 3.7 | atmospheric diffusion 2.64, deposition 1.99, steady state 1.60, boundary layer 1.21 | 772-774; 875-889; 290, 914-923 | 8.3 stability paragraph (deposition velocity pp.914-923 is new: dry deposition of PM at the receptor fence, not yet in any note) |
| Stull (met83f) | plume centerline 3.7, mixed layer 3.3, stable boundary 2.8, pollutant dispersion 2.5 | none above 1.1 -- the dispersion chapter is self-contained | 739-749 (read, U); 191-200, 409, 433 (stable boundary layer, not read) | 8.4.2 night hours: the stable-BL chapter pp.191-200 is what tab:pgclass E-G rests on |
| Mensink & Matthias 2021 (disp83j) | source apportionment 6.3, ship emissions 6.2, traffic emissions 4.9, street canyon 4.0 | street canyons 2.14, particulate matter 1.95, scenarios 1.40 | 56-63; 68, 96, 119, 308-310; 127-129; 265-275 | 8.4.5 ship emissions pp.308-310 (unread) beside the vessel-dose table; traffic emissions pp.56-63 (unread) for the emission-factor row |

## 2. Next extractor runs (own-vocabulary comb, lift-ranked question strings; new tags)
python hh_reading_extract.py "text_lit\dbx_met\Spatial Linear Models*.txt" --auto SpatialLinear --tag stat85d --question "haul road|measurement error|nugget effect|spatial confounding|partial sill|sample semivariogram|random variables"
python hh_reading_extract.py "text_lit\dbx_met\Atmospheric Chemistry and Physics*.txt" --auto AtmosphericChemistry --tag disp83n --question "pasquill stability|gaussian plume|deposition velocity|sulfur dioxide|atmospheric diffusion|deposition|steady state|boundary layer"
python hh_reading_extract.py "text_lit\dbx_met\Practical_Meteorology*.txt" --auto PracticalMeteorology --tag met83g --question "stable boundary|plume centerline|mixed layer|pollutant dispersion|static stability"
python hh_reading_extract.py "text_lit\dbx_met\Air Pollution Modeling*2021*.txt" --auto 2021Clemens --tag disp83o --question "ship emissions|traffic emissions|source apportionment|street canyon|street canyons|particulate matter|scenarios"

## 3. Shelves not yet combed, with seeds for the graph (run hh_reading_graph.py first, then the extractor on its --question line)
| book | why it is on the thesis line (freight x planning x EJ) | proposed --seed | --auto slug to confirm in text_lit/terms/terms_index_v1.csv |
|---|---|---|---|
| Pulugurtha, O'Loughlin & Hallmark 2008, Transportation, Land Use, Planning, and Air Quality | the planning half of the thesis: truck routing, land use and near-road exposure in one volume; tab:remedy's "designated truck routes" row has no planning citation | "truck route|land use|environmental justice|freight|near-road" | Transportation_Land_Use (two copies; use the dbx_met one) |
| Li, Hoi, Mok & Yuen 2023, Air Quality Monitoring and Advanced Bayesian Modelling | low-cost sensor calibration and Bayesian spatial fusion -- the 8.4 receptor-calibration and melding items | "low-cost sensor|calibration|bayesian|spatial interpolation|measurement error" | Air_Quality_Monitoring |
| Clark 2009, Transport Modeling for Environmental Engineers | the line-source and deposition formalism the RLINE kernel assumes, in textbook form | "line source|gaussian plume|deposition|turbulent diffusion|advection" | Transport_modeling (the Solutions volume is a twin; exclude) |
| Turner 1970 Workbook, second half | pp.44-86 (fumigation, multiple sources, averaging time) -- section P stopped at p.43 | "fumigation|averaging time|multiple sources|sampling time|effective height" | Workbook |

## 4. What the lift tables say about the method itself
Stull's table has no non-seed phrase above lift 1.1: once the seeds are set, the dispersion chapter's neighbourhood is already the seeds. That is
the case where frequency and association agree and the comb is done. Zimmerman's `sample' stem at lift 3.6 is a stemming artefact (sample
semivariogram, sampling design) and is excluded from the question strings; a stem that gains lift only through one bigram should be folded
into that bigram -- a rule for hh_reading_graph.py v0.4.2, not applied tonight.

## 5. Addendum (2026-10-14 09:59 CDT) -- why the three extractor calls matched nothing, and the calls that run
`--auto` is a case-insensitive substring of the slug or file column of text_lit/terms/terms_index_v1.csv (hh_reading_extract.py v0.4.4, pick_terms).
The slugs carry underscores -- Spatial_Linear_Models_..., Atmospheric_Chemistry_and_Physics_..., Air_Pollution_Modeling_..._2021_Clemens_Mens,
Practical_Meteorology_2015_... -- and the chat transcripts strip underscores, which is how `SpatialLinear' came to be typed from them. `--question`
splits on `;`, not `|` (a `|`-joined string is one unmatched term). Corrected calls:

python hh_reading_extract.py "text_lit\dbx_met\Spatial Linear Models*.txt" --auto Spatial_Linear --tag stat85d --question "haul road;measurement error;nugget effect;spatial confounding;partial sill;sample semivariogram;random variables"
python hh_reading_extract.py "text_lit\dbx_met\Atmospheric Chemistry and Physics*.txt" --auto Atmospheric_Chemistry --tag disp83n --question "pasquill stability;gaussian plume;deposition velocity;sulfur dioxide;atmospheric diffusion;deposition;steady state;boundary layer"
python hh_reading_extract.py "text_lit\dbx_met\Air Pollution Modeling*2021*.txt" --auto 2021_Clemens --tag disp83o --question "ship emissions;traffic emissions;source apportionment;street canyon;street canyons;particulate matter;scenarios"
python hh_reading_extract.py "text_lit\dbx_met\Practical_Meteorology*.txt" --auto Practical_Meteorology --tag met83g --question "stable boundary;plume centerline;mixed layer;pollutant dispersion;static stability"

If `--auto` still reports 0: `type text_lit\terms\terms_index_v1.csv | findstr /I spatial` and use the slug column verbatim. If a glob matches the
dbx_met and repo twins of one book, pass the dbx_met file name explicitly.

## 6. Reading list appended (from the graph layer, not from priors)
| # | text | pages the graph points at | section it feeds | status |
|---|---|---|---|---|
| AD | Zimmerman & Ver Hoef, haul-road case: design and fit | 25-26, 231-234 | 8.1 beside S4; 8.3 kernel form | queued, stat85d part 1 |
| AE | Seinfeld & Pandis, dry deposition velocity of particles | 914-923, 290 | 8.3: deposition as the receptor-fence sink the kernel omits | queued, disp83n |
| AF | Stull, stable boundary layer | 191-200, 409, 433 | 8.4.2 night hours; the E-G premise of tab:pgclass | queued, met83g |
| AG | Mensink & Matthias 2021, ship emissions; traffic emission factors | 308-310; 56-63 | 8.2.2 vessel dose; emission-factor row of tab:measures | queued, disp83o |
| AH | Pulugurtha, O'Loughlin & Hallmark 2008 | graph not yet run | the planning half of the thesis; tab:remedy truck-route row | hh_reading_graph.py --seed "truck route;land use;environmental justice;freight;near-road" |
| AI | Li, Hoi, Mok & Yuen 2023 | graph not yet run | 8.4 calibration; Bayesian melding item | --seed "low-cost sensor;calibration;bayesian;spatial interpolation;measurement error" |
| AJ | Turner 1970 Workbook, second half | 44-86 | 8.3 fumigation, averaging time, multiple sources | extractor on the Workbook slug, --question "fumigation;averaging time;multiple sources;sampling time;effective height" |

## 5. Addendum (2026-10-14 09:59 CDT) -- why the three extractor calls matched nothing, and the calls that run
`--auto` is a case-insensitive substring of the slug or file column of text_lit/terms/terms_index_v1.csv (hh_reading_extract.py v0.4.4, pick_terms).
The slugs carry underscores -- Spatial_Linear_Models_..., Atmospheric_Chemistry_and_Physics_..., Air_Pollution_Modeling_..._2021_Clemens_Mens,
Practical_Meteorology_2015_... -- and the chat transcripts strip underscores, which is how `SpatialLinear' came to be typed from them. `--question`
splits on `;`, not `|` (a `|`-joined string is one unmatched term). Corrected calls:

python hh_reading_extract.py "text_lit\dbx_met\Spatial Linear Models*.txt" --auto Spatial_Linear --tag stat85d --question "haul road;measurement error;nugget effect;spatial confounding;partial sill;sample semivariogram;random variables"
python hh_reading_extract.py "text_lit\dbx_met\Atmospheric Chemistry and Physics*.txt" --auto Atmospheric_Chemistry --tag disp83n --question "pasquill stability;gaussian plume;deposition velocity;sulfur dioxide;atmospheric diffusion;deposition;steady state;boundary layer"
python hh_reading_extract.py "text_lit\dbx_met\Air Pollution Modeling*2021*.txt" --auto 2021_Clemens --tag disp83o --question "ship emissions;traffic emissions;source apportionment;street canyon;street canyons;particulate matter;scenarios"
python hh_reading_extract.py "text_lit\dbx_met\Practical_Meteorology*.txt" --auto Practical_Meteorology --tag met83g --question "stable boundary;plume centerline;mixed layer;pollutant dispersion;static stability"

If `--auto` still reports 0: `type text_lit\terms\terms_index_v1.csv | findstr /I spatial` and use the slug column verbatim. If a glob matches the
dbx_met and repo twins of one book, pass the dbx_met file name explicitly.

## 6. Reading list appended (from the graph layer, not from priors)
| # | text | pages the graph points at | section it feeds | status |
|---|---|---|---|---|
| AD | Zimmerman & Ver Hoef, haul-road case: design and fit | 25-26, 231-234 | 8.1 beside S4; 8.3 kernel form | queued, stat85d part 1 |
| AE | Seinfeld & Pandis, dry deposition velocity of particles | 914-923, 290 | 8.3: deposition as the receptor-fence sink the kernel omits | queued, disp83n |
| AF | Stull, stable boundary layer | 191-200, 409, 433 | 8.4.2 night hours; the E-G premise of tab:pgclass | queued, met83g |
| AG | Mensink & Matthias 2021, ship emissions; traffic emission factors | 308-310; 56-63 | 8.2.2 vessel dose; emission-factor row of tab:measures | queued, disp83o |
| AH | Pulugurtha, O'Loughlin & Hallmark 2008 | graph not yet run | the planning half of the thesis; tab:remedy truck-route row | hh_reading_graph.py --seed "truck route;land use;environmental justice;freight;near-road" |
| AI | Li, Hoi, Mok & Yuen 2023 | graph not yet run | 8.4 calibration; Bayesian melding item | --seed "low-cost sensor;calibration;bayesian;spatial interpolation;measurement error" |
| AJ | Turner 1970 Workbook, second half | 44-86 | 8.3 fumigation, averaging time, multiple sources | extractor on the Workbook slug, --question "fumigation;averaging time;multiple sources;sampling time;effective height" |

## 5. Addendum (2026-10-14 09:59 CDT) -- why the three extractor calls matched nothing, and the calls that run
`--auto` is a case-insensitive substring of the slug or file column of text_lit/terms/terms_index_v1.csv (hh_reading_extract.py v0.4.4, pick_terms).
The slugs carry underscores -- Spatial_Linear_Models_..., Atmospheric_Chemistry_and_Physics_..., Air_Pollution_Modeling_..._2021_Clemens_Mens,
Practical_Meteorology_2015_... -- and the chat transcripts strip underscores, which is how `SpatialLinear' came to be typed from them. `--question`
splits on `;`, not `|` (a `|`-joined string is one unmatched term). Corrected calls:

python hh_reading_extract.py "text_lit\dbx_met\Spatial Linear Models*.txt" --auto Spatial_Linear --tag stat85d --question "haul road;measurement error;nugget effect;spatial confounding;partial sill;sample semivariogram;random variables"
python hh_reading_extract.py "text_lit\dbx_met\Atmospheric Chemistry and Physics*.txt" --auto Atmospheric_Chemistry --tag disp83n --question "pasquill stability;gaussian plume;deposition velocity;sulfur dioxide;atmospheric diffusion;deposition;steady state;boundary layer"
python hh_reading_extract.py "text_lit\dbx_met\Air Pollution Modeling*2021*.txt" --auto 2021_Clemens --tag disp83o --question "ship emissions;traffic emissions;source apportionment;street canyon;street canyons;particulate matter;scenarios"
python hh_reading_extract.py "text_lit\dbx_met\Practical_Meteorology*.txt" --auto Practical_Meteorology --tag met83g --question "stable boundary;plume centerline;mixed layer;pollutant dispersion;static stability"

If `--auto` still reports 0: `type text_lit\terms\terms_index_v1.csv | findstr /I spatial` and use the slug column verbatim. If a glob matches the
dbx_met and repo twins of one book, pass the dbx_met file name explicitly.

## 6. Reading list appended (from the graph layer, not from priors)
| # | text | pages the graph points at | section it feeds | status |
|---|---|---|---|---|
| AD | Zimmerman & Ver Hoef, haul-road case: design and fit | 25-26, 231-234 | 8.1 beside S4; 8.3 kernel form | queued, stat85d part 1 |
| AE | Seinfeld & Pandis, dry deposition velocity of particles | 914-923, 290 | 8.3: deposition as the receptor-fence sink the kernel omits | queued, disp83n |
| AF | Stull, stable boundary layer | 191-200, 409, 433 | 8.4.2 night hours; the E-G premise of tab:pgclass | queued, met83g |
| AG | Mensink & Matthias 2021, ship emissions; traffic emission factors | 308-310; 56-63 | 8.2.2 vessel dose; emission-factor row of tab:measures | queued, disp83o |
| AH | Pulugurtha, O'Loughlin & Hallmark 2008 | graph not yet run | the planning half of the thesis; tab:remedy truck-route row | hh_reading_graph.py --seed "truck route;land use;environmental justice;freight;near-road" |
| AI | Li, Hoi, Mok & Yuen 2023 | graph not yet run | 8.4 calibration; Bayesian melding item | --seed "low-cost sensor;calibration;bayesian;spatial interpolation;measurement error" |
| AJ | Turner 1970 Workbook, second half | 44-86 | 8.3 fumigation, averaging time, multiple sources | extractor on the Workbook slug, --question "fumigation;averaging time;multiple sources;sampling time;effective height" |

## 7. Reading list appended (2026-10-14 12:21 CDT) -- the model families TL named, matched to what is on the shelf or free
| # | text | status on shelf | why | seeds for the graph |
|---|---|---|---|---|
| AK | Ben-Akiva & Lerman 1985, Discrete Choice Analysis (already cited as benakiva1985 in 8.1) | cited, not combed; PDF not in text_lit | the nested-logit / IIA argument of 8.1 is asserted from memory of ch. 3.7 and 10; a comb would give the page-anchored form | "nested logit;independence from irrelevant alternatives;random utility;route choice;value of time" |
| AL | Cascetta 2009, Transportation Systems Analysis (cited as cascetta2009) | cited, not combed | assignment and the separating-cut argument of the carrier panel (ch. 5-6) | "user equilibrium;stochastic assignment;path flow;link flow;origin destination" |
| AM | Daganzo 2005, Logistics Systems Analysis (cited as daganzo2005) | cited, not combed | the discontinuous allocation under scale economies in the 8.1 Note line | "economies of scale;dispatching;terminal;cycle time;continuous approximation" |
| AN | Lee, Singh & Cho 2021, Deep Learning for Hydrometeorology and Environmental Science | on the shelf (dbx_met), text layer present, never combed | the Bayesian/deep-learning-for-meteorology line TL named; its chapters on LSTM for station series and on uncertainty are the nearest fit to a KSAV-driven stability model | "long short-term memory;uncertainty;bayesian neural;boundary layer;downscaling;ensemble" |
| AO | Li, Hoi, Mok & Yuen 2023 (AI in queue) | on the shelf | Bayesian model class selection and sensor fusion -- the M4 posture in a monitoring context | as in AI |
Data these models would need and do not yet have: a route sample (S4) for AK-AM; sub-hourly met at the receptors or AERMET-grade inputs for AN.
None is a dream: the first is one GPA or NPMRDS grant away, the second is the 1-minute ASOS already in met/ksav_1min_hourly_v1.csv.
