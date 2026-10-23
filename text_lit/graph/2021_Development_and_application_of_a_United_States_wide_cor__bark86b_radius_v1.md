# 2021 Development and application of a United States-wide correction for PurpleAir PM2.5 data.txt -- radius 1.089 (edge length 1/PMI), seeds ['hourly', 'relative humidity', 't640', 'rmse', 'collocation'], 9 phrases in radius, 6 paragraphs of 193 (R4b), coverage 8/9

## p.1 para 2 -- hits: rmse; relative humidity; concentrations; fem; 24 h average

Received: 16 October 2020 – Discussion started: 2 December 2020
Revised: 27 April 2021 – Accepted: 29 April 2021 – Published: 22 June 2021
Abstract. PurpleAir sensors, which measure particulate matter (PM), are widely used by individuals, community groups, and other organizations including state and local air monitoring agencies. PurpleAir sensors comprise a massive global network of more than 10 000 sensors. Previous performance evaluations have typically studied a limited number of PurpleAir sensors in small geographic areas or laboratory environments. While useful for determining sensor behavior and data normalization for these geographic areas, little work has been done to understand the broad applicability of these results outside these regions and conditions. Here, PurpleAir sensors operated by air quality monitoring agencies are evaluated in comparison to collocated ambient air quality regulatory instruments. In total, almost 12 000 24 h averaged PM2.5 measurements from collocated PurpleAir sensors and Federal Reference Method (FRM) or Federal Equivalent Method
(FEM) PM2.5 measurements were collected across diverse regions of the United States (US), including 16 states. Consistent with previous evaluations, under typical ambient and smoke-impacted conditions, the raw data from PurpleAir sensors overestimate PM2.5 concentrations by about 40 % in most parts of the US. A simple linear regression reduces much of this bias across most US regions, but adding a relative humidity term further reduces the bias and improves consistency in the biases between different regions. More complex multiplicative models did not substantially improve results when tested on an independent dataset. The final PurpleAir correction reduces the root mean square error (RMSE) of the raw data from 8 to 3 μg m−3, with an average FRM or FEM concentration of 9 μg m−3. This correction equation, along with proposed data cleaning criteria, has been applied to PurpleAir PM2.5 measurements across the US on the
AirNow Fire and Smoke Map (https://fire.airnow.gov/, last access: 14 May 2021) and has the potential to be successfully used in other air quality and public health applications.

## p.1 para 3 -- hits: concentrations

Introduction
Fine particulate matter (PM2.5, the mass of particles with aerodynamic diameters smaller than 2.5 μm) is associated with a number of negative health effects (Schwartz et al.,
1996; Pope et al., 2002; Brook et al., 2010). Short-term and long-term exposures to PM2.5 are associated with increased mortality (Dominici et al., 2007; Franklin et al., 2007; Di et al., 2017). Even at low PM2.5 concentrations, significant health impacts can be seen (Bell et al., 2007; Apte et al.,
2015), and small increases of only 1–10 μg m−3 can increase negative health consequences (Di et al., 2017; Bell et al.,
2007; Grande et al., 2020). In addition to health effects,
PM2.5 can harm the environment, reduce visibility, and damage materials and structures (Al-Thani et al., 2018; Ford et al., 2018). Understanding PM2.5 at fine spatial and temporal resolutions can help mitigate risks to human health and the environment, but the high cost and complexity of conventional monitoring networks can limit network density (Snyder et al., 2013; Morawska et al., 2018).

## p.2 para 1 -- hits: relative humidity; collocation; temperature

K. K. Barkjohn et al.: Development and application of a United States-wide correction for PM2.5 data from air quality monitoring agencies to individuals. Sensors offer the ability to measure air pollutants at higher spatial and temporal scales than conventional monitoring networks with potentially less specialized operating knowledge and cost. However, concerns remain about air sensor data quality (Clements et al., 2019; Williams et al., 2019). Typically, air sensors require correction to become more accurate compared to regulatory monitors. A best practice is to locate air sensors alongside regulatory air monitors to understand their local performance and to develop corrections for each individual sensor (Jiao et al., 2016; Johnson et al., 2018; Zusman et al., 2020). For optical particulate matter (PM) sensors, correction procedures are often needed due to both the changing optical properties of aerosols associated with both their physical and chemical characteristics (Levy Zamora et al.,
2019; Tryner et al., 2019) and the influence of meteorological conditions including temperature and relative humidity
(RH) (Jayaratne et al., 2018; Zheng et al., 2018). In addition, some air sensors have out-of-the box differences and low precision between sensors of the same model (Feenstra et al.,
2019; Feinberg et al., 2018). Although collocation and local correction may be achievable for researchers and some air monitoring agencies, it is unattainable for many sensor users and community groups due to lack of access and proximity to regulatory monitoring sites.

## p.2 para 2 -- hits: concentrations; temperature

PurpleAir sensors are a PM sensor package consisting of two laser scattering particle sensors (Plantower PMS5003), a pressure–temperature–humidity sensor (Bosch BME280), and a WiFi-enabled processor that allows the data to be uploaded to the cloud and utilized in real time. The low cost of outdoor PurpleAir sensors (USD 230–260) has enabled them to be widely used with thousands of sensors publicly reporting across the US. Previous work has explored the performance and accuracy of PurpleAir sensors under outdoor ambient conditions in a variety of locations across the United
States including in Colorado (Ardon-Dryer et al., 2020;
Tryner et al., 2020a); Utah (Ardon-Dryer et al., 2020; Kelly et al., 2017; Sayahi et al., 2019); Pennsylvania (Malings et al., 2020); North Carolina (Magi et al., 2019); and in California, where the most work has occurred to date (Ardon-Dryer et al., 2020; Bi et al., 2020; Feenstra et al., 2019; Mehadi et al., 2020; Schulte et al., 2020; Lu et al., 2021). Their performance has been explored in a number of other parts of the world as well including in Korea (Kim et al., 2019),
Greece (Stavroulas et al., 2020), Uganda (McFarlane et al.,
2021), and Australia (Robinson, 2020). Additional work has been done to evaluate their performance under wildland-firesmoke-impacted conditions (Bi et al., 2020; Delp and Singer,
2020; Holder et al., 2020), indoors (Z. Wang et al., 2020), and during laboratory evaluations (Kelly et al., 2017; Kim et al., 2019; Li et al., 2020; Mehadi et al., 2020; Tryner et al.,
2020a; Zou et al., 2020a, b). The performance of their dual
Plantower PMS5003 laser scattering particle sensors has also been explored in a variety of other commercial and custombuilt sensor packages (He et al., 2020; Tryner et al., 2019;
Kuula et al., 2020a; Ford et al., 2019; Si et al., 2020; Zou et al., 2020b; Tryner et al., 2020b). Although not true of all types of PM2.5 sensors, previous work with PurpleAir sensors and other models of Plantower sensors has shown that the sensors are precise, with sensors of the same model measuring similar PM2.5 concentrations (Barkjohn et al., 2020;
Pawar and Sinha, 2020; Malings et al., 2020). However, extensive work with PurpleAir and Plantower sensors has often shown deficiencies in the accuracy of the measurement, resulting in the need for correction. A number of previous corrections have been developed; however, they are typically generated for a specific region, season, or condition, and little work has been done to understand how broadly applicable they are (Ardon-Dryer et al., 2020; Magi et al., 2019; Delp and Singer, 2020; Holder et al., 2020; Tryner et al., 2020a;
Robinson, 2020). Although location-specific and individual sensor corrections may be ideal, the high precision suggests that a single correction across PurpleAir sensors may be possible. This is especially important since having multiple corrections can make it difficult for many sensor users to know which correction is best for their application.

## p.19 para 12 -- hits: relative humidity

Liu, X. G., Cheng, Y. F., Zhang, Y. H., Jung, J. S., Sugimoto, N., Chang, S. Y., Kim, Y. J., Fan, S. J., and
Zeng, L. M.: Influences of relative humidity and particle chemical composition on aerosol scattering properties during the 2006 PRD campaign, Atmos. Environ., 42, 1525–1536, https://doi.org/10.1016/j.atmosenv.2007.10.077, 2008.

## p.19 para 13 -- hits: hourly; concentrations

LRAPA: LRAPA PurpleAir Monitor Correction Factor History, available at: https://www.lrapa.org/DocumentCenter/View/4147/
PurpleAir-Correction-Summary (last access: 10 June 2021),
2018.
Lu, Y., Giuliano, G., and Habre, R.: Estimating hourly PM2.5 concentrations at the neighborhood scale using a low-cost air sensor network: A Los Angeles Case Study, Environ. Res., 195, 110653, https://doi.org/10.1016/j.envres.2020.110653, 2021.

