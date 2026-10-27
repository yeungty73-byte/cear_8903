# noelke2022.txt -- radius 2.068 (edge length 1/PMI), seeds ['centroid', 'classification', 'holc', 'coverage'], 5 phrases in radius, 7 paragraphs of 136 (R4b), coverage 5/5

## p.4 para 1 -- hits: centroid; holc

Nardone et al link census tracts to HOLC ratings by assigning tracts to the rating of the
HOLC area that contained the census tract centroid [13]. Because census tracts and HOLC
areas have irregular shapes, and one census tract can intersect with multiple HOLC areas that
have different ratings, it is not guaranteed that this approach assigns the HOLC rating to a
tract that covers the largest portion of the tract’s area.

## p.4 para 2 -- hits: classification; holc

Assigning HOLC ratings to census tracts
Previous studies took different approaches when classifying census tracts in terms of HOLC
ratings. Here, we identify key empirical choices (to be) made when classifying tracts and subse-
quently explore how they affect the predictive validity of the resulting classification.

## p.7 para 1 -- hits: classification; percentage

Methods
Classifications. Using the procedure outlined above, we obtained the percentage tract
area that is covered with A, B, C, and D rated areas, and unrated (U). For each tract, the sum
of A, B, C, D and U is equal to 100%. A tract can be 100% covered by one type of rating (except
U), or any combination of ratings, e.g., 80% A and 20% B.

## p.7 para 2 -- hits: coverage; classification; percentage

We then construct six sets of classifications, numbered from 1 to 6. Each set consists of five
individual classifications, numbered from 1 to 5. The sets differ in terms of how much detail of the
original percentages (measuring the percentage of the tract area covered by a given rating) they
preserve and how many ratings they combine. For example, for classification set 1, we coarsen
each percentage coverage variable into 10 percentage point wide bins, creating a variable with 10
ordered values, where 1 corresponds to percentages equal to zero and less than 10, 2 corresponds
to percentages equal to or greater than 10, but less than 20, and so forth. More specifically:
Set 1. Each percentage variable is coarsened into 10 percentage point wide bins, resulting in
variables with 10 ordered values, where 1 = [0%,. . .,10%), 2 = [10%,. . .,20%), . . ., 10 =
[90%,. . .,100%].

## p.19 para 2 -- hits: classification

The two-rating classification breaks apart the “Only or mainly B” classification into three
subclasses: “Only B”, “Mainly B, some A”, and “Mainly B, some C or D”. The best performing
subclass “Mainly B, some A” is associated with a 2.2 unit reduction, while the worst perform-
ing subclass “Mainly B, some C or D” is associated with a 4.2 unit reduction in expected adult
household income rank, an effect nearly twice the size. Only B rated tracts are associated with
a 2.5 unit reduction, which falls in between the two aforementioned. These results are intuitive,
reflecting the hazardous effects of C and D ratings and protective effects of A ratings that we
observe overall, even among tracts that are predominantly covered by B rated areas.

## p.19 para 3 -- hits: coverage; classification; holc

Discussion
This study has examined different approaches for linking past neighborhood HOLC ratings to
present day census tracts to facilitate future scholarship on the long-term effects of this racist
federal policy. We empirically examined different approaches for classifying census tracts in
terms of historical HOLC ratings when census tracts are covered by multiple areas with differ-
ent grades or only partially covered by HOLC-rated areas. We generated 54 classifications that
group census tracts in different ways and seven datasets that vary thresholds for including
tracts based on minimum rated HOLC area coverage. Using cross-validation with OLS regres-
sion, we identified features of classifications that improve predictive validity and identified
specific classifications with high predictive validity. We derived a 10-class classification that is
easy to use and interpret and achieves 90% of the predictive performance of the predictively
optimal 40-class classification.

## p.19 para 4 -- hits: classification

Very detailed classifications had poor predictive validity. The main exception is that if cen-
sus tracts are covered by multiple ratings, classifications that consider up to two ratings (the
one covering the most and the one covering the second most area) have better predictive per-
formance than classifications considering only one rating. The 10-class classification we derive
for applied research therefore includes single-letter (“Mainly A”, “Only B”, . . .) and two-letter
classes (“Mainly B, Some A”, “Mainly D, some C”, . . .).

