# batterman2015temporal.txt -- radius 1.817 (edge length 1/PMI), seeds ['vehicle class', 'day of week', 'model performance', 'independent', 'limitations'], 9 phrases in radius, 8 paragraphs of 139 (R4b), coverage 9/9

## p.5 para 2 -- hits: vehicle class; used; using

Fleet mix allocation factors can utilize different systems of classifying vehicles. Here the
two-class system mentioned earlier is used: non-commercial (e.g., passenger) and
commercial (e.g., trucks and buses) vehicles. Summed across vehicle classes, Σk=1 ... 2
FMNFC(i),k = 1 for each road link i. Fleet mix allocation factors were also derived using
Table VM-4 in the FHWA Highway Statistics Series (http://www.fhwa.dot.gov/
policyinformation/statistics/2010/vm4.cfm) and information from the US EPA Emission
Inventory Improvement Program (http://www.epa.gov/ttn/chief/eiip/).

## p.5 para 3 -- hits: vehicle class; day of week

The monthly temporal allocation factor, MAFNFC(i),k,MON(t), typically ranges from 0.9 to
about 1.1. Summed across the 12 months, Σt=1..12 MAFt = 12. The day-of-week factor,
DAFNFC(i),k,DAY(t), has greater variation and potentially strong dependence on vehicle class.

## p.5 para 4 -- hits: independent; day of week; vehicle class; tafs; site

Summed across the 7 days in a week, Σt=1..7 DAF NFC(i),k,DAY(t) = 7 for each vehicle class
k and road type NFC(i). The hour-of-day factor, HAFNFC(i),HR(t),DT(t), gives the diurnal
pattern, e.g., the bimodal weekday pattern associated with morning and afternoon rush hour
periods, and a unimodal pattern on weekends. Summed across the 24 h in a day, Σt=1 ... 24
HAFNFC(i),DT(t),HR(t) = 1 for each road type and day type. Eq. (1) accounts for interactions
between the hour-of-day and day-of-week profiles, but otherwise TAFs are assumed to be
independent (e.g., HAFs do not depend on month), thus providing a parsimonious set of
profiles. Since all sites were located on major freeways, we did not distinguish by road type.

## p.6 para 3 -- hits: used; using; site

Separate analyses were performed for total and commercial traffic. Differences between
sites were compared using t and Mann–Whitney U tests, and Spearman correlation
coefficients.
Adjusted normalized volumes were used to quantify volume changes on holidays and to
identify days with unusually high or low volumes, differing by more than 25% from that
expected. Days of “abnormal” traffic activity across the study region were identified by first
flagging days when the adjusted normalized volume at a site deviated by at least 25% of the
norm. Next, to exclude localized events, e.g., accidents or construction, only those days
when at least half of the sites had such deviations were considered. The 25% constraint was
subsequently relaxed to 10%. This analysis examined total daily volume. Meteorological
data on days with unexpectedly low volumes were examined to identify if adverse driving
conditions were present. Meteorological data for this purpose were obtained from the
National Oceanic and Atmospheric Administration's Quality Controlled Local
Climatological Data (http://cdo.ncdc.noaa.gov/qclcd/QCLCD) for four airport sites in the
study area (Detroit City Airport, Detroit Metro Airport, Grosse Pointe Farms, St. Clair
Shores).

## p.6 para 4 -- hits: model performance; independent; used; using; tafs; site

The performance of Eq. (1) was evaluated for the three sets of TAFs using scatter and trend
plots, correlation coefficients, and the median relative absolute bias (MRAB, the median of |
Pt – Ot|/Ot, where Pt and Ot are predicted and observed vehicle counts overall hours t). For
diagnostic purposes, these statistics were stratified by day and site. To highlight effects of
temporal adjustments, the vehicle mix factor in Eq. (1) was not used. Instead, the measured
volume (total or commercial) for the year was used. A final evaluation examined model
performance at the I-96 EH site, which represents an independent dataset not used to
develop the TAFs.

## p.6 para 5 -- hits: site

3. Results
3.1. Data availability
Data availability was high. At the sites recording total vehicle counts, availability averaged
over 90% (hours with valid data). Some data were missing-at-random, but more were
missing in extended blocks due to equipment malfunction. Traffic interruptions (e.g., from
Batterman et al. Page 6
Atmos Environ (1994). Author manuscript; available in PMC 2015 July 01.

## p.13 para 1 -- hits: limitations; site

4.1. Study limitations
We recognize several limitations. Monitoring sites are subject to faults, full or partial
outages (e.g., loss of a lane or direction), and various errors and biases leading to counting
or classification errors. While sensors are very reliable and the count data had undergone
extensive validation, we experienced multiple and mostly short-term outages; some partial
outages also occurred. The use of multiple sites and years of data should minimize such
errors. Most of the permanent counting stations were installed on large freeways in Detroit,
and trends across sites were generally very similar. Both vehicle mix and temporal patterns
can vary on different road types, e.g., arterials and collectors (Lindhjem and Shepard, 2007),
and hourly volume on city streets would depend on traffic flow volume, road capacity, the
type of intersection, signaling, driver behavior, and other factors. Thus, a greater diversity of
roads and urban areas should be evaluated. Traffic activity patterns in the study region do
not necessarily pertain to traffic activity elsewhere, including rural areas. Our division of
non-commercial and commercial activity is approximate and has limitations. These
categories are important since most non-commercial or passenger vehicles in the U.S. use
spark ignition (gasoline) engines, while commercial vehicles are larger and predominantly
diesel-powered. However, these distinctions are not necessarily reflected in the FHWA
classes, which are based on vehicle size and axle counts. Finally, we examined only a subset
of factors that constitute vehicle activity, e.g., vehicle speed and acceleration were not
evaluated.

## p.13 para 2 -- hits: tafs

4.2. Significance – air quality emissions inventory and modeling
Both annual average and short-term (e.g., 1-h) concentrations must be evaluated to ensure
compliance with air quality standards. U.S. EPA suggests the use of an allocation factor to
estimate peak-hour volume from AADT values (U.S. Environmental Protection Agency,
2013). Dispersion modeling of traffic-related air pollutants, described elsewhere (Cook et
al., 2008; Heist et al., 2013) would benefit by an improved representation of traffic activity
since uncertainties in emissions inventories, and hourly emissions estimates in particular, are
large, and since temporal patterns of heavy duty and other high-emitting vehicles have not
been described accurately (Lindhjem et al., 2012). Our findings support ongoing
improvements to SMOKE that separate TAFs for commercial and non-commercial vehicles,
and that distinguish weekday, Saturday and Sunday profiles.

