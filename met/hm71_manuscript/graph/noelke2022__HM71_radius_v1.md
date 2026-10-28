# noelke2022.txt -- radius 2.230 (edge length 1/PMI), seeds ['redlining', 'classification', 'unrated', 'health', 'predictive validity'], 7 phrases in radius, 4 paragraphs of 136 (R4b), coverage 7/7

## p.3 para 2 -- hits: health; predictive validity; classification; redlining; predictive; predictively optimal

To our knowledge, this is the first paper to empirically examine different approaches to
classifying 2010 census tracts in terms of HOLC grades and to develop predictively optimal
classifications for linking neighborhood redlining to present day health outcomes. We use a
machine learning approach that provides us with both a yardstick to evaluate features of classi-
fications in terms of predictive validity and to derive a predictively optimal classification, i.e., a
classification that explains variation in present day census tract outcomes. More generally, this
work also illustrates how machine learning can be used in the social sciences to optimize
assignment or classification processes that are sometimes performed in an ad-hoc manner.

## p.3 para 3 -- hits: classification; redlining; health

While previous work has focused on single health outcomes and data for specific states or
cities, we employ a total of 17 census tract outcomes to explore the properties of different clas-
sifications across all US census tracts that are covered (non-tangentially) by HOLC-rated
areas. We consider both health outcomes and social determinants of health that mediate some
of the health effects of redlining. And, our census tract HOLC classification data is publicly
available on our project website at data.diversitydataki ds.org/dataset/holc_census_tracts-
1930s-home-owner-loan-corpo ration—holc—neighborhood-gr ades-for-u-s—census-trac.

## p.4 para 5 -- hits: classification; redlining; unrated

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

## p.4 para 6 -- hits: unrated

Minimal coverage. Some tracts are only marginally covered by HOLC areas. Is there a
minimal threshold we should impose when classifying tracts in terms of HOLC ratings? For
example, tract C is 28% covered by D and B rated area, and 72% covered by unrated area.

