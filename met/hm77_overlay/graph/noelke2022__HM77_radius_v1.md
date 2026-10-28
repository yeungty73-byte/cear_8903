# noelke2022.txt -- radius 2.275 (edge length 1/PMI), seeds ['area covered', 'unrated', 'classification', 'water', 'overlap'], 5 phrases in radius, 6 paragraphs of 136 (R4b), coverage 5/5

## p.4 para 3 -- hits: classification; area covered

Size of area covered. Should classifications account for the size of the area covered by a
given rating? For example, in Fig 1, Tract B is 92% covered by B ratings, while tract b is 43%
covered by B ratings. Should we assign Tract B and b to the same or different classes?

## p.4 para 4 -- hits: overlap

Single vs. multiple ratings. We found 60% of tracts that are non-tangentially covered by
HOLC-rated areas are covered by two or more ratings. When a census tract is covered by
more than one rating, should we consider only the rating covering the largest part of the cen-
sus tract, or should we also consider additional ones? For example, in Fig 1, tracts A and a, as
well as C and c overlap with HOLC areas that have different ratings. Tract c’s area is 47% cov-
ered by B and 44% by D rated areas. Should we focus on the B rating and ignore the D rating,
or consider both?

## p.4 para 5 -- hits: classification; area covered; unrated

Absolute vs. relative size. For tracts intersecting with different rated areas, do we need to
consider the absolute or just the relative size of the area covered by the different rated areas?
For example, tract C is 21% covered by D and 7% covered by B rated area, while tract a is 84%
covered by D and 19% covered by B rated area. We could assign them to the same two-rating
class, e.g., “Mainly D, some B”, based on ordering the rankings for each tract in terms of the
area covered. If we accordingly just consider the relative sizes of the areas for each tract, both C
and a would belong to the same class, because, for each tract, D-rated areas cover more than
A-rated areas. We could also assign them to different classes, if our classification algorithm
would consider the absolute size of the area covered by the different ratings. The D-rated area
covers a much larger proportion of tract a compared to C (84% vs. 21%) and leveraging that
information might prove consequential for predicting the long-term effects of redlining.
“Unrated” as a separate grade. Do tracts that are only partially covered by one or more
HOLC areas belong to the same or different classes? For example, if Tract B is 92% covered by A
ratings and 8% covered by unrated area and Tract b is 43% covered by A rated area and 57% cov-
ered by unrated area, should they both be rated A? In exploratory analyses, we observed that tracts
with larger portions of unrated area have on average better outcomes, perhaps because some of
these unrated areas were later incorporated into affluent suburbs. Jacoby et al [10] find unrated
areas to have higher prevalence of firearm assaults (compared to A-rated areas). We could there-
fore either include un-ratedness (U) as its own category or treat it as missing at random.

## p.4 para 6 -- hits: area covered; unrated

Minimal coverage. Some tracts are only marginally covered by HOLC areas. Is there a
minimal threshold we should impose when classifying tracts in terms of HOLC ratings? For
example, tract C is 28% covered by D and B rated area, and 72% covered by unrated area.

## p.6 para 1 -- hits: classification

Squares (OLS) regression [15]. We repeated the analysis on seven different datasets that
exclude tracts at different rates based on a threshold for minimum area that needs to be cov-
ered by HOLC ratings. With the data generated from the cross-validation experiments, we
study which features of the classifications impact their predictive validity and how, identify
predictively optimal classifications, and we identify a parsimonious 10-class classification for
applied research. Finally, we compare the predictive validity of the classifications thus identi-
fied to classifications used in previous research.

## p.6 para 2 -- hits: water; area covered

Materials and methods
Data
Shapefiles. We rely on HOLC rating maps published by Nelson et al. [16] and 2019
TIGER/Line Shapefiles for census tracts, area hydrography, and core-based statistical areas
from the Census Bureau [17–19]. We start with selecting all census tracts within the 143 Core
Based Statistical Areas that have a HOLC rating, excluding any census tract that has zero total
population. This limits the pool of census tracts from approximately 73,000 to 44,730. We
exclude water areas from the census tract and HOLC polygon areas in the study area. We com-
bine census tract and HOLC polygons using the ArcMap Union tool and calculate the propor-
tion of census tract area that is covered by A, B, C, D and U grades. We initially include all
census tracts that are at least 1% covered by either A, B, C, or D rated areas, which are 14,639
census tracts prior to additional exclusions due to missing outcome data.

