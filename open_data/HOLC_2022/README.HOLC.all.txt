File: HOLC.pwms.20220304.xlsx
Version: 1.0
Date: March 4th, 2022
Authors: H Lane (haley_lane@berkeley.edu); Prof. R Morello-Frosch (rmf@berkeley.edu); Prof. J Marshall (jdmarsh@uw.edu); Prof. J Apte (apte@berkeley.edu)

Raw air pollution and demographics data compiled for 148 census urbanized areas with 202 HOLC mapped cities for the year 2010 at a census block level (n=1,952,135 blocks). Dataset was compiled as described in Lane, et al (2022, DOI:https://doi.org/10.1021/acs.estlett.1c01012).

Inputs:
1. Shapefiles developed using HOLC redlining maps provided by the Mapping Inequality Project (Nelson, et al.; https://dsl.richmond.edu/panorama/redlining/#loc=5/39.1/-94.58&text=downloads) and U.S. Census Bureau 2010 TIGER/Line Shapefiles for census blocks (https://www.census.gov/geographies/mapping-files/time-series/geo/tiger-line-file.2010.html).
2. CACES land use regression model results for NO2 and PM2.5 for year-2010 (caces.us).
3. 2010 U.S. census population and demographics data at a census block level.

Columns:
"CUA" - census urbanized area name
"City" - HOLC mapped city name as defined in Mapping Inequality shapefiles
"GEOID" - census block fips code
"grade" - HOLC map grade [A,B,C,D]; grade = N indicates that census block does not overlap with a HOLC map
"PHOLC" - portion of census block population attributed to a given grade (method described in Lane, et al., 2022 - S1.1)
"asian", "black","hispanic", "white","other","total" - population of a race/ethnicity group or overall ("total") for the given census block in 2010, as described in Lane, et al, 2022
"no2" - census block NO2 pollution level (ppb)
"pm25 - census block PM2.5 concentration (micrograms per meter cubed)


