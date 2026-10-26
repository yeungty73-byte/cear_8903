# 2021 Development and application of a United States-wide correction for PurpleAir PM2.5 data.txt -- radius 1.333 (edge length 1/PMI), seeds ['dataset', 'meteorological', 'concentration', 'distributions'], 5 phrases in radius, 4 paragraphs of 193 (R4b), coverage 5/5

## p.1 para 2 -- hits: dataset; concentration; concentrations

Received: 16 October 2020 – Discussion started: 2 December 2020
Revised: 27 April 2021 – Accepted: 29 April 2021 – Published: 22 June 2021
Abstract. PurpleAir sensors, which measure particulate matter (PM), are widely used by individuals, community groups, and other organizations including state and local air monitoring agencies. PurpleAir sensors comprise a massive global network of more than 10 000 sensors. Previous performance evaluations have typically studied a limited number of PurpleAir sensors in small geographic areas or laboratory environments. While useful for determining sensor behavior and data normalization for these geographic areas, little work has been done to understand the broad applicability of these results outside these regions and conditions. Here, PurpleAir sensors operated by air quality monitoring agencies are evaluated in comparison to collocated ambient air quality regulatory instruments. In total, almost 12 000 24 h averaged PM2.5 measurements from collocated PurpleAir sensors and Federal Reference Method (FRM) or Federal Equivalent Method
(FEM) PM2.5 measurements were collected across diverse regions of the United States (US), including 16 states. Consistent with previous evaluations, under typical ambient and smoke-impacted conditions, the raw data from PurpleAir sensors overestimate PM2.5 concentrations by about 40 % in most parts of the US. A simple linear regression reduces much of this bias across most US regions, but adding a relative humidity term further reduces the bias and improves consistency in the biases between different regions. More complex multiplicative models did not substantially improve results when tested on an independent dataset. The final PurpleAir correction reduces the root mean square error (RMSE) of the raw data from 8 to 3 μg m−3, with an average FRM or FEM concentration of 9 μg m−3. This correction equation, along with proposed data cleaning criteria, has been applied to PurpleAir PM2.5 measurements across the US on the
AirNow Fire and Smoke Map (https://fire.airnow.gov/, last access: 14 May 2021) and has the potential to be successfully used in other air quality and public health applications.

## p.1 para 3 -- hits: concentration; concentrations

Introduction
Fine particulate matter (PM2.5, the mass of particles with aerodynamic diameters smaller than 2.5 μm) is associated with a number of negative health effects (Schwartz et al.,
1996; Pope et al., 2002; Brook et al., 2010). Short-term and long-term exposures to PM2.5 are associated with increased mortality (Dominici et al., 2007; Franklin et al., 2007; Di et al., 2017). Even at low PM2.5 concentrations, significant health impacts can be seen (Bell et al., 2007; Apte et al.,
2015), and small increases of only 1–10 μg m−3 can increase negative health consequences (Di et al., 2017; Bell et al.,
2007; Grande et al., 2020). In addition to health effects,
PM2.5 can harm the environment, reduce visibility, and damage materials and structures (Al-Thani et al., 2018; Ford et al., 2018). Understanding PM2.5 at fine spatial and temporal resolutions can help mitigate risks to human health and the environment, but the high cost and complexity of conventional monitoring networks can limit network density (Snyder et al., 2013; Morawska et al., 2018).

## p.3 para 6 -- hits: dataset; distributions; meteorological; concentration

Subsetting the Iowa dataset
Initially, there were 10 907 pairs of 24 h averaged collocated data from Iowa, which was 55 % of the entire collocated dataset. In order to better balance the dataset among the states and to avoid building a correction model that is weighted too heavily towards the aerosol and meteorological conditions experienced in Iowa, the number of days from
Iowa was reduced to equal the size of the California dataset, the state with the next largest quantity of data (29 % of the entire collocated dataset). When reducing the Iowa dataset, the high-concentration data were preserved. Although high
24 h PM2.5 averages occurred less frequently, they may have larger public health consequences and be of greater interest to communities. To preserve more of the high-concentration data, the Iowa PurpleAir PM2.5 data were split into 10 bins from 0–64 μg m−3 by 6.4 μg m−3 increments. Since there were fewer data in the higher-concentration bins, all data in bins 6–10 (≥25 μg m−3) were included, and an equal number of randomly selected data points was selected from each of the other four bins (N = 649). The subset and full complement of Iowa data were compared visually, and the distributions of the temperature and RH for both datasets were similar (Fig. S1), with a similar range of dates represented from September 2017 until January of 2020.

## p.3 para 7 -- hits: dataset

2.2
Air monitoring instruments and data retrieval
2.2.1
PurpleAir sensors
The PurpleAir sensor contains two Plantower PMS5003 sensors, labeled as channel A and B, that operate for alternating 10 s intervals and provide 2 min averaged data (prior to
30 May 2019, this was 80 s averaged data). Plantower sensors measure 90◦light scattering with a laser using 680 ± 10 nm wavelength light (Sayahi et al., 2019) and are factory calibrated using ambient aerosol across several cities in China
(Malings et al., 2020). The Plantower sensor reports estimated mass of particles with aerodynamic diameters < 1 μm
(PM1), < 2.5 μm PM2.5, and < 10 μm (PM10). These values are reported in two ways, labeled as cf_1 and cf_atm, in the
PurpleAir dataset, which match the “raw” Plantower outputs.

