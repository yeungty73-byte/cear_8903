=== p.1 === 
Re-formulation of plume spread for near-surface dispersion 
Akula Venkatram a, Michelle G. Snyder b,*, David K. Heist b, Steven G. Perry b, 
William B. Petersen c, Vlad Isakov b a University of California, Riverside, CA 92521, USA b U.S. Environmental Protection Agency, Of ce of Research and Development, National Exposure Research Laboratory, Atmospheric Modeling and Analysis 
Division, Research Triangle Park, NC 27711, USA c William B. Petersen Consulting, Research Triangle Park, NC, USA h i g h l i g h t s 
  Historically, plume spread was based on the Prairie Grass study (Barad, 1958). 
  The Idaho Falls (Finn et al., 2010) dataset indicates need for spread reformulation. 
  Spread equations are reformulated from eddy diffusivity & mass conservation. 
  New plume spread formulations are evaluated with new and historical datasets. 
  Model results are improved with the new surface plume spread formulations. 
a r t i c l e i n f o 
Article history: 
Received 2 January 2013 
Received in revised form 
23 May 2013 
Accepted 28 May 2013 
Keywords: 
Plume spread 
Near surface dispersion 
Surface releases 
Similarity theory 
Model performance 
Prairie Grass experiment 
Idaho Falls experiment 
RLINE a b s t r a c t 
Recent concerns about effects of automobile emissions on the health of people living close to roads have motivated an examination of models to estimate dispersion in the surface boundary layer. During the development of a new line source dispersion model, RLINE (Snyder et al., 2013), analysis of data from a tracer  eld study led to a re-examination of near-surface dispersion resulting in new formulations for horizontal and vertical plume spread presented in this paper. The equations for vertical spread use the solution of the two-dimensional diffusion equation, in which the eddy diffusivity, based on surface layer similarity, is a function of surface micrometeorological variables such as surface friction velocity and 
MonineObukhov length. The horizontal plume spread equations are based on Eckman s (1994) suggestion that plume spread is governed by horizontal turbulent velocity  uctuations and the vertical variation of the wind speed at mean plume height. Concentration estimates based on the proposed plume spread equations compare well with data from both the Prairie Grass experiment (Barad, 1958) as well as the recently conducted Idaho Falls experiment (Finn et al., 2010). One of the major conclusions of this study is that the plume spreads as well as the wind speed used to estimate concentrations in a dispersion model form a set of coupled variables. 
Published by Elsevier Ltd. 
1. Introduction 
New interest in modeling dispersion from surface releases has been sparked by recent studies showing that people living and working near roadways are exposed to elevated levels of pollution and are at increased risk of respiratory problems (e.g., Nitta et al., 1993; McConnell et al., 2006), birth and developmental defects (e.g., Wilhelm and Ritz, 2003), premature mortality (e.g., 
Finkelstein et al., 2004; Jerrett et al., 2005), cardiovascular effects 
(e.g., Peters et al., 2004; Riediker et al., 2004), and cancer (e.g., 
Harrison et al., 1999; Pearson et al., 2000). The near roadway pollutants originate primarily from automobiles and trucks, which are near surface releases. 
In response to this concern with the health effects, the USEPA initiated a program to examine the many factors that in uence the dispersion of mobile source emissions and develop a line source model, RLINE (Snyder et al., 2013), to model roadway impacts. The model development program included a tracer  eld study (Finn et al., 2010) in Idaho Falls to provide new data for examining near-surface dispersion from a line source. An analysis of the Idaho 
Falls data indicated that currently used dispersion curves (Briggs, 
1982; Venkatram, 1992), based on the Prairie Grass  eld study 
* Corresponding author. 
E-mail address: Snyder.Michelle@epa.gov (M.G. Snyder). 
Contents lists available at SciVerse ScienceDirect 
Atmospheric Environment journal homepage: www.elsevier.com/locate/atmosenv 
1352-2310/$ e see front matter Published by Elsevier Ltd. 
http://dx.doi.org/10.1016/j.atmosenv.2013.05.073 
Atmospheric Environment 77 (2013) 846e855 
 
=== p.2 === 
(Barad, 1958) do not provide a satisfactory description of both the new and historical data. This led to a reformulation of the plume spread equations, which is the primary topic of this paper. 
2. Current plume spread formulation and evaluation 
Vertical dispersion in the surface layer is well understood. The underlying theory has a long history (e.g., Chaudhry and Meroney, 
1973; van Ulden, 1978), and has been evaluated extensively with data from  eld studies and wind tunnel experiments. This theoretical understanding has been translated into formulations for plume spreads that are used in dispersion models such as AERMOD 
(Cimorelli et al., 2005). These formulations are functions of micrometeorological variables, such as surface friction velocity and 
MonineObukhov length, and have been evaluated with data from the Prairie Grass  eld study (Barad, 1958). Examples are those proposed by Venkatram (1982) and Briggs (1982). A version of this equation is included in AERMOD (Cimorelli et al., 2005). 
The equations for plume spread are evaluated within the framework of the Gaussian dispersion model for estimating the concentration at a receptor, (x, y, z), 
C x;y;z  
Q 
  
2pszsyU 
  exp 
  
  1 
 z   zs sz 
 2  
  exp 
  
  1 
 z   zs sz 
 2   
  exp 
  y2 
2s2y 
! 
; 
(1) where sy and sz are a measure of plume spread in the horizontal and vertical, respectively, Q is the emission rate, U is the near surface wind speed, and zs is the source height. 
In this paper, we adopt the plume spread equations incorporated in AERMOD (Cimorelli et al., 2005; Venkatram, 1992) to be representative of formulations in current use. The vertical spread, sz, of a surface release is estimated from sz   
   p q u*x 
U 
 1   0:7 x 
L 
  1=3L > 0:0 
  
   p q u*x 
U 
1   0:0006 x 
L 
 2 
1=2 
L < 0:0 
(2) where 
L is the 
MonineObukhov length de ned byL    T0u3 
*= kgQ0 , Q0 is the surface kinematic heat  ux, u* is the surface friction velocity, g is the acceleration due to gravity, T0 is a reference temperature, and k is the von Karman constant taken to be 0.40. 
The horizontal spread of the plume used in Equation (1) is a purely empirical equation that  ts the data from Prairie Grass 
(Cimorelli et al., 2005): 
sy   svx 
U  1   78X  0:3 where X   svx 
Uzi 
(3) and sv is the standard deviation of the horizontal velocity  uctuations and zi is the mixed layer height. 
Under low wind speeds, horizontal meandering of the wind spreads the plume over large azimuth angles, which might lead to concentrations upwind relative to the vector averaged wind direction. We account for meandering by adopting the approach in 
AERMOD (Cimorelli et al., 2005) which assumes that when the mean wind speed is close to zero, the horizontal plume spread covers 360 . Then, the concentration is taken to be a weighted average of concentrations of two possible states: a random spread state, and a plume state. In the random spread state, the release is allowed to spread radially in all horizontal directions. Then, the horizontal distribution in Equation (1) is replaced by: 
H x; y;    fr 
2pr    1   fr  
       
2p p sy exp 
  y2 
2s2y 
! 
; 
(4) where the  rst term represents the random state in which the plume spread covers 2p radians, and r is the distance between the source and receptor. The second term is the plume state corresponding to the Gaussian distribution. 
The plume is transported at an effective velocity given by 
Ue   s2 u   s2 v   U z 2 
1=2 
  
2s2 v   U z 2 
1=2 ; 
(5) where U z  is the wind speed evaluated at the mean plume height and the expression assumes that sv z su. The mean plume height, z, a function of vertical spread, is formulated in Section 3. Note that the effective velocity is non-zero even when the mean velocity is zero. The minimum value of the effective velocity, Ue, is 2sv. 
The weight for the random component in Equation (4) is taken to be fr   2s2 v 
U2e ; 
(6) 
This ensures that the weight for the random component goes to unity when the mean wind approaches zero. The success of this meandering correction depends on measurements of sv, which presumably re ect meandering when the wind speed is close to zero. If measurements are not available, we have to estimate sv from other meteorological variables (see Cimorelli et al., 2005). 
The need to specify an effective wind speed, Ue, in Equations 
(1)e(6) highlights a problem with the application of the Gaussian dispersion equation to releases in the surface layer, where the wind speed varies rapidly with height. However, if the source height and the receptor height are close to zero, and the receptor is close to the line source, the ground-level concentration is insensitive to the choice of the height to evaluate the wind speed because the ground-level concentration is inversely proportional to the product szU (see Equation (2)), which is independent of U. When the release and receptor heights are non-zero, the concentration becomes more sensitive to U. This point is discussed in detail in Section 3. 
We  rst examine the performance of current formulations for plume spread using data from the two  eld studies described next. 
2.1. Evaluation with Prairie Grass  eld study 
In each experiment of the Prairie Grass Project (Barad, 1958) the tracer, SO2, was released from a point location at a height of 0.46 m, for an interval of 10 min, and the concentration was sampled along 
 ve semi-circular arcs at distances of 50, 100, 200, 400, and 800 m from the release. The samplers on the arcs were spaced at 2  intervals on the  rst four arcs, and at 1  on the 800-m arc for a total of 
545 sampler locations. Roughly half of the 70 experiments were conducted under stable conditions, which covered both low and high wind-speed conditions. The mean wind was measured at 8 levels ranging from 0.125 m to 16 m. The standard deviation of the horizontal wind direction and vertical velocity  uctuations used in this study were derived from bivane measurements at a height of 
2 m. The micrometeorological inputs, u* and L, computed by  tting 
MeO velocity and temperature pro les to tower measurements, are taken from van Ulden (1978). Lee and Irwin (1997)  tted 
Gaussian distributions to the concentrations along each arc and derived horizontal spreads and peak concentrations for each arc. 
 
=== p.3 === 
These data were obtained from Arhus University, Denmark at http://envs.au.dk/en/knowledge/air/models/background/omlprairie/ excelprairie/. 
Model performance estimates of concentration are compared qualitatively to measurements with the use of scatter plots. In addition, model performance is quanti ed using the performance statistics as described in Venkatram (2008). The quantitative model performance measures used here are the geometric mean bias (mg), the geometric standard deviation (sg) and the fraction of estimates within a factor of two of the measured value (fac2). Venkatram s de nition of mg suggests that a model is over predictive when mg < 1. We have  ipped the ratio of observed-to-predicted concentrations here, so that mg > 1 is indicative of a model overprediction; mg < 1 is indicative of a model under-prediction. To avoid the effect of outliers on the computation of these statistics, we use the following de nitions of the geometric mean bias and standard deviation: 
mg   median 
 Cp 
Co 
  ; 
(7) and sg   exp ln F  
    p erf  1 AF  
! 
; 
(8) where C is the concentration, either observed (subscript  o ) or predicted (subscript  p ), F is taken to be 2, AF is the fraction of the ratio, Cp/(Comg), between F 1 and F, and erf 1 is the inverse error function. 
Equation 
(8) is equivalent to 
 tting a lognormal distribution to the values of Cp/Co between 0.5 and 2, so sg equals one when 100% of the predictions lie within a factor of two interval. 
Only when values are outside of a factor of two interval is the value of sg greater than one. Observed and predicted concentrations are paired in time and space. 
Fig. 1 shows the performance of Equations (2) and (3) applied within the RLINE framework, a line source model described in the companion paper (Snyder et al., 2013). While this model is based on numerically approximating a line with point sources, in this application we used the calculation of concentration from one point source. The model is generally unbiased in stable conditions and overestimates in unstable conditions. Although there is inevitable scatter, most of the model estimates are within a factor of two of the observations. The bottom panels of Fig. 1 show that the model has a tendency to overpredict the peak concentrations at all downwind distances for all conditions. 
The performance of Equation (3) in describing the horizontal spread is seen in Fig. 2. The observed horizontal spreads were estimated by  tting a Gaussian distribution to the ground-level concentration at each radial distance from the source. The biases in sy contribute to the biases seen in the estimated concentrations presented in Fig. 1. 
How do these dispersion formulations derived from Prairie 
Grass work for Idaho Falls? We brie y describe the Idaho Falls experiment before answering this question. 
2.2. Evaluation with Idaho Falls  eld experiment 
The  eld study was conducted in 2008 (Finn et al., 2010) near 
NOAA s Grid 3 diffusion grid at the Department of Energy s Idaho 
Fig. 1. Comparison of concentration estimates from Equations (1)e(6) to observations at Prairie Grass. Bottom panel compares mean of the estimated peak concentrations at each downwind distance with corresponding observations. 
 
=== p.4 === 
National Laboratory (INL). The Grid 3 area on the INL is located across a broad, relatively  at plain on the western edge of the Snake 
River Plain in southeast Idaho. The objective of the study was to examine the impact of roadway sound barriers on dispersion of emissions from a line source. The tracer, SF6, was released simultaneously from two 54 m line sources positioned one meter above ground level, representing pollutant source roadway. One of the releases was 6 m upwind (generally) of a 90 m long and 6 m high noise barrier while the other release was without a barrier. The tracer was sampled on identical grids of 58 samplers extending out to 180 m in the general downwind direction from the source. Two of the samplers were deployed upwind of the release line to check for possible upwind tracer dispersion. Bag samplers were positioned at 1.5 m AGL in a rectangular array from 18 to 180 m downwind of the source line. The SF6 tracer was simultaneously released from the line source for each grid beginning 15 min before the sampler measurements started to establish a quasi-steady state concentration  eld and continued until the end of each test. An array of six 3-d sonic anemometers was deployed for sensing winds and turbulence. Five tests were conducted during the study, each spanning a 3-h period broken into 15-min tracer sampling intervals. One test was conducted in unstable conditions, one in neutral conditions, and three in stable conditions. The micrometeorological conditions corresponding to these test are shown in 
Table 1. 
The sampler density was greatest near the sources and decreased in the downwind direction. A single tracer line source was used to simulate roadway emissions for the primary and control experimental grids. 
Test 1 was conducted on October 9, 2008 from 1230 to 1530 h 
Mountain Standard Time (MST) in neutral stability conditions. 
Winds were generally well in excess of 5 m s 1 and skies were heavily overcast. Test 2 was conducted on October 17, 2008 from 
1300 to 1600 h MST in unstable conditions. Skies were clear and sunny throughout the test period and winds were light from 1 to 
3 m s 1. Test 3 was conducted on October 18, 2008 from 1600 to 
1900 h MST in weakly stable conditions. The wind direction was very close to ideal until the last hour of the experiment when a transition in the wind  eld occurred. Skies were clear throughout the experiment. Test 4 was conducted in moderately to strongly stable conditions but was not used because the wind direction was unfavourable with respect to the source and sampler grid orientation. Test 5 was conducted on October 24, 2008 from 1800 to 
2100 h MST in moderate to strongly stable conditions. 
Again we computed the concentrations associated with the 
 nite line source using RLINE (Snyder et al., 2013) with the dispersion parameters of Equations (2) and (3). The surface roughness length, z0, was found to be 0.053 m, which was obtained by  tting the MonineObukhov (MO) similarity pro le to the wind speeds measured at the 3 m sonic anemometer level during a set of trials in which the wind direction was within 20 degrees from the normal to the line source. 
Fig. 3 shows the comparison between concentration estimates and concentrations made at the samplers in the Idaho Falls experiments. The model estimates and the observations correspond to the maximum at each downwind distance. Although there is a high degree of correlation between model estimates and observations, the concentrations are underestimated at low concentrations for the neutral and slightly stable cases. There is a slight tendency for the concentrations to be overestimated during the highly unstable conditions of Test 2. During the very stable conditions of Test 
5, there are a number of concentration values that are underestimated by close to a factor of two. 
Although most of the model estimates are within a factor of two of the observed values, it is clear from Fig. 3 that the discrepancies show a trend with concentrations. The concentrations during stable and neutral conditions are substantially underestimated. These results motivated a reexamination of the plume dispersion equations, which we describe in the next section. 
3. Reformulated plume spreads and evaluation 
The starting point of the reformulation is the model proposed by van Ulden (1978) and evaluated with observations from the Prairie 
Grass experiment (Barad, 1958). This model, which is similar to those developed by others (Chaudhry and Meroney, 1973), is based on the solution of the eddy diffusivity based mass conservation 
Fig. 2. Comparison of sy estimates from Equation (3) with measured values at Prairie Grass. The solid line represents the one-to-one line, the parallel dashed lines represent factor of two intervals. 
Table 1 
Summary of the conditions during each day of the Idaho Falls 2008  eld test. 
Test day 
L (m) u* (m s 1) 
Reference wind speed (m s 1) 
Wind direction 
(deg) 
1 e Slightly 
Convective 
 (500e181.8) 
0.52e0.88 
5.5e8.1 
192.7e228.1 
2 e Convective 
 (29.8e1.7) 
0.15e0.34 
0.7e2.5 
189e203.9 
3 e Slightly 
Stable 
 (35.3e62.0) 
0.28e0.35 
3.2e3.6 
202e208.6 
5 e Stable 
 (4.9e17.3) 
0.05e0.19 
1.6e2.4 
194.1e230.8 
 
=== p.5 === 
equation. This starting point, together with the observation that mean plume height and vertical spread are closely related parameters, suggests beginning with a derivation of the mean plume height and then relating that to vertical spread. 
The crosswind integrated concentration associated with a point source at ground-level with strength Q, is taken to satisfy 
U z  vC vx   v vz 
  
K z  vC vz 
  
(9) 
If we assume that the wind speed, U(z), and the eddy diffusivity 
K(z) are described by power laws 
U z    Ur 
  z zr 
 p ; 
(10) and 
K z    Kr 
  z zr 
 n 
(11) where Ur and Kr are values at a reference height zr, Equation (9) has the solution 
C x; z  
Q 
  A 
Uz exp 
  
  
 Bz z 
 s  
(12) where the mean plume velocity, U, and mean plume height, z, are de ned by 
U   
Z 
CU z dz 
Z 
Cdz and z   
Z 
Czdz 
Z 
Cdz ; 
(13) the constants in the solution are 
B   G 2=s  
G 1=s  and A   sB 
G 1=s ; 
(14) where G(p) is the gamma function given by 
Z N xp 1exp  x dx, and s   p   n   2: 
(15) 
From the relationship for plume variance 
(i.e. 
s2 z   R z2Cdz= R Cdz) the mean plume height, z, is related to plume spread by sz   fzz; 
(16) where fz     G 3=s =G 1=s   1=B2  1=2. Substituting Equations (10) and (12) into Equation (13) results in 
U   fuUr 
  z zr 
 p 
  fuU z ; 
where fu   G 
 p   1 s 
  
= 
  
G 
 1 s 
  
Bp 
  
: 
(17) 
Fig. 3. Comparison of maximum concentration estimates based on plume dispersion Equations (1)e(3) with corresponding observations from Idaho Falls. The solid line represents the one-to-one line, the parallel dashed lines represent factor of two intervals. 
 
=== p.6 === 
The important result that is used in the subsequent analysis can be derived from the previous equations (van Ulden, 1978): 
dz dx   sBs K z  
U z z: 
(18) 
Because z is related to the plume sz through Equation (16), the result (18) becomes the primary equation to estimate plume spread. As in van Ulden (1978), we will assume that Equation (18) holds even when Equation (15) is not satis ed. The justi cation is provided by the results obtained by van Ulden (1978). 
To make progress, we will assume that at the asymptotic limits of neutral, stable, and unstable conditions, the eddy diffusivity can be written as K z    au*zn 
Lj:1 n, where a is a constant. Note n   1 represents neutral conditions, n   0 to very stable conditions, and n   3/2 to very unstable conditions. 
Then, if we substitute Equations (10) and (11) into Equation (18) and integrate, we  nd zw 
 u* 
Ur xjLj1 nzp r 
  
 p 2 n  ; 
(19) which reduces, using Equation (10), to zw 
  u* 
U z  xjLj1 n 
  
 2 n  
: 
(20) 
Note that Equation (20) is implicit in z because U is evaluated at z. We compute the wind speed at the mean plume height by solving the following equation iteratively, sz   f  x; u*; L; U z  ; 
(21) where the mean plume height for a Gaussian distribution is given by z   sz 
    p r exp 
  
  1 
 zs sz 
 2  
  zserf 
  zs    p sz 
  
: 
(22) 
From Equation (22) the mean plume height depends on the vertical spread. 
3.1. Vertical spread, sz 
To obtain an expression for sz for neutral conditions (n   1), we use the relationship between szand z (from Equation (16))to reduce 
Equation (20) to: 
sz   a u*x 
Ue ; 
(23) where a is a constant that is evaluated empirically. In applications of this model, Ue is substituted for U z , see Equation (5). 
The stable velocityasymptote U z wu*z=L leads tosz w L2/3x1/3and an equation that interpolates between the neutral and stable limits becomes sz   a u* 
Ue x 
1   bsu* 
Ue x jLj 
2=3 
: 
(24) 
To derive the unstable sz asymptote, we take n   3/2, and obtain szw u*=Ue 2x2=jLj; 
(25) and the semi-empirical formulation for sz under unstable conditions becomes sz   a u* 
Ue x 
  
1   bu 
 u* 
Ue x jLj 
   
: 
(26) 
Note that these expressions for sz are implicit because the wind speed, Ue, on the right hand side of the equation is a function of z, which in turn is a function of sz. 
Fig. 4. Idaho Falls 2009 ( 
) and Prairie Grass ( ) normalized concentration vs. x/jLj. The solid and dashed lines represent Equation (24), for stable, and Equation (26), for convective, with u*/Ue values representative of the range of values in the  eld studies. 
Fig. 5. Calculated and measured wind tunnel sz as a function of downwind distance. 
The sz was calculated with a source height of 0.9 m and an initial sz of 0.4 m. 
 
=== p.7 === 
Briggs (1982) and Venkatram (1982, 1992) used a similar approach to connect the asymptotic limits of the crosswind integrated concentrations. But they used the expression for the crosswind concentration to derive the expression for the vertical plume spread rather than connecting the asymptotes of the actual plume spreads, as we have done here. This explains the difference between the current formulation and the earlier ones. 
3.2. Horizontal spread, sy 
Estimates of horizontal dispersion in the surface layer are largely based on Taylor s theory (1921) for dispersion in homogeneous turbulence based on a Lagrangian time scale, i.e. travel time. However, travel time cannot be de ned unambiguously because the wind speed varies with height, therefore there is no theoretically justi ed choice for the Lagrangian time scale. Equations currently in use for sy, such as those proposed by Irwin (1983) and Draxler 
(1976), use the wind speed at a speci c height, usually the source height, to estimate the travel time and the Lagrangian time scale is a purely empirical  t. Eckman (1994) showed that the variation of sy with distance, the initial linear increase followed by a smaller increase with distance (or travel time) could be explained by the increase of the wind speed with height if one assumed that sy is governed by the small time expression 
Fig. 6. Comparison of sy estimates from new Equations (30b and 31b) with measured values from the Prairie Grass  eld study. 
Fig. 7. Comparison of concentration estimates from new Equations (30) and (31) to observations at Prairie Grass. Bottom panel compares mean of the maximum estimated concentrations at each downwind distance with corresponding observations. 
 
=== p.8 === 
dsy dx   sv 
U ; 
(27) where sv is the standard deviation of the horizontal velocity  uctuations, even when it does not vary with height, and the mean plume velocity, U, is de ned by the Equation (13). 
Using a numerical solution of van Ulden s (1978) expression for z, Eckman (1994) showed that Equation (27) provides an excellent description of horizontal spread data from a variety of studies. 
Thus, Eckman s formulation avoids the arbitrariness entailed in specifying travel time and it also incorporates our current understanding of the effects of stability on dispersion. Eckman (1994) provides a useful analytical approximation for sy based on the numerical integration of Equation (27). In this paper, we adopt 
Equation (27) to derive expressions for the horizontal spread, sy. 
We integrate Equation (27) using Equations (17) and (20) to obtain sywsv u* sz 
 sz jLj 
 1 n ; 
(28) taking z as a constant fraction of sz. An expression for sy that interpolates between the neutral and very stable and unstable conditions is given by sy   c sv u* sz 
  
1   d sz jLj 
 1 n ; 
(29) where c and d are empirical constants; the value of d depends on the sign of L. Note that the wind speed and the vertical and horizontal spreads that appear in the equation to compute concentration depend on each other, and cannot be calculated independently. 
3.3. Evaluation of plume spread equations with Prairie Grass and 
Idaho Falls data 
We can evaluate the empirical constants in the vertical spread 
Equations, (24) and (26), at Prairie Grass and Idaho Falls by comparing the measured and modeled crosswind integrated concentrations. The measurements from a  nite line source (54 m) at 
Idaho Falls were converted to those corresponding to an equivalent in nite line source using an approach described in Heist et al. 
(2009). Cy, the crosswind integrated concentrations, is inversely proportional to szwhen scaled with u*, L and Q. Since sz is a strong function of x/jLj and a weaker function of u*/Ue, Fig. 4 shows a comparison of the normalized concentration (Cy) as a function of x/ jLj for values of u*/Ue that are representative of the range of observations in the two  eld studies. Based on this analysis the coef cients from Equations (24) and (26) that best represent these datasets are a   0.57, bs   1.5 and bu   0.5. 
We further test this new vertical dispersion formulation by using measured sz from the wind tunnel studies. A series of wind tunnel experiments were performed in EPA boundarylayer wind tunnel (Heist et al., 2009) to examine the effect of roadway con gurations (including noise barriers and roadway depression relative to the surrounding terrain) on the dispersion of traf c-related pollutants. The data for a  at roadway are used here in evaluating the vertical dispersion formulations. Vertical 
Fig. 8. Comparison of maximum concentration estimates based on new dispersion Equations (30) and (31) with corresponding observations from Idaho Falls. Parallel lines denote factor of two intervals. 
 
=== p.9 === 
concentration  elds (typically unavailable in  eld studies) are particularly useful for estimating vertical dispersion. 
In Fig. 5 the measured sz values from the wind tunnel experiment are shown with the calculated sz using Equation (26) at the neutral limit. We assume that the emissions are at a height of 0.9 m with sz0   0.4 m. (based on the size of the roughness elements on the model roadway). The apparent offset between the modeled and measure sz is likely to be from the initial mixing near the source. 
However, this  gure shows agreement between the measured and calculated vertical dispersion growth rates. 
For the horizontal dispersion formulation (29), we used the 
Prairie Grass data to determine the coef cients. The sy s were determined by  tting a Gaussian distribution to the concentrations measured at each downwind distance. Based on the comparison of 
Equation (29) for sy with these estimates, the coef cients that best represent these data were found to be c   1.6 (for all conditions) and d   2.5 for stable conditions and d   1 for convective conditions. 
The comparisons of model to data using these coef cients are shown in Fig. 6. Overall, these new horizontal dispersion formulations produce geometric mean values near unity for all stabilities and nearly all of the estimated sy values are within a factor of two of the observed values. In addition, comparison of 
Figs. 2 and 6 shows that the new horizontal spread equations describe the data considerably better than the empirical Equation (3). 
The constants that provide the best  t between model estimates for the vertical spread are: 
sz   0:57 u* 
Ue x 
  
1   3 u* 
Ue x 
L 
2=3  1 for L > 0:0 
(30a) 
  0:57 u* 
Ue x 
  
1   1:5 
 u* 
Ue x jLj 
   for L < 0:0; 
(30b) and for the horizontal spread are: 
sy   1:6 sv u* sz 
1   2:5 sz 
L for L > 0:0: 
(31a) 
  1:6 sv u* sz 
  
1   sz jLj 
  1=2 for L < 0:0 
(31b) 
A comparison of Figs. 1 and 7 shows the new formulations for plume spreads yield concentration estimates that compare better with observed values (at Prairie Grass) than those based on the earlier Equations (2) and (3). 
As Fig. 3 indicates for Idaho Falls, Equations (2) and (3) applied within the RLINE model yield concentration estimates that show systematic biases relative to the observed values. These biases are reduced substantially in the results corresponding to Equations 
(30) and (31) as seen by comparing Figs. 3 and 8. Looking at the concentration pro le as a function of downwind distance (Fig. 9) the new formulations, provide improvement. However, concentrations are still underestimated particularly for the very stable cases. This underestimation is substantially reduced if RLINE is run without the meander algorithm, which suggests that the treatment of wind meander might require modi cation. 
4. Summary 
Results from a recently conducted  eld study in Idaho Falls (Finn et al., 2010) allowed us to re-examine dispersion formulations for near-surface releases. This paper proposes new formulations for horizontal and vertical plume spread for releases in the near surface boundary layer. The equations for vertical spread are functions of downwind distance and surface micrometeorological variables including surface friction velocity and MonineObukhov length. The theoretical foundation of these equations is the mass conservation equation expressed in terms of the eddy diffusivity based on 
Fig. 9. Comparison of mean maximum modeled concentrations at each downwind distance with corresponding observations at Idaho Falls. 
 
=== p.10 === 
surface layer similarity. This approach has been demonstrated by van Ulden (1978) and others (Gryning et al., 1983) to provide an excellent description of dispersion of surface releases. 
The horizontal plume spread equations are based on Eckman s 
(1994) suggestion that horizontal plume spread is governed by horizontal turbulent velocity  uctuations and the vertical variation of the wind speed at mean plume height. The resulting equations explicitly relate horizontal plume spread to vertical plume spread, anddo not contain any references to a Lagrangian time scale, which is often used in currently used formulations (Irwin,1983 for example). 
The new equations for horizontal plume spread yield estimates that compare well with observations from the Prairie Grass experiment. 
Concentration estimates based on the proposed plume spread equations compare well with data from the Prairie Grass experiment (Barad, 1958) as well as the recently conducted Idaho Falls experiment (Finn et al., 2010). One of the major conclusions of this study is that the plume spreads as well as the wind speed used to estimate concentrations are variables that need to be consistent with each other. 
Disclaimer 
The United States Environmental Protection Agency through its 
Of ce of Research and Development funded and managed the research described here. It has been subjected to Agency s administrative review and approved for publication. 
Acknowledgments 
The authors would like to thank our colleagues Drs. Kirk Clawsen, Denis Finn, and Richard Eckman of the National Oceanic and 
Administration s Air Resources Laboratory for providing the Idaho 
Falls tracer data and for their insightful interpretation of the data. 
The authors would also like to thank the members of the U. S. 
EPA near-road program. The authors are grateful to Dr. Valerie 
Garcia of EPA s National Exposure Research Laboratory, and Dr. 
Richard Baldauf of the EPA Of ce of Transportation and Air Quality for their collaboration throughout the model development process. 
In addition, we are thankful for the laboratory support from Dr. 
Laurie Brixey. 
References 
Barad, M., 1958. Project Prairie Grass. a Field Program in Diffusion AFCRF-tr-58-235. 
Briggs, G.A., 1982. Similarity forms for ground-source surface-layer diffusion. 
Boundary Layer Meteorology 23, 489e502. 
Chaudhry, F.H., Meroney, R.H., 1973. Similarity theory of diffusion and the observed vertical spread in the diabatic surface layer. Boundary Layer Meteorology 3, 
405e415. 
Cimorelli, A.J., Perry, S.G., Venkatram, A., Weil, J.C., Paine, R.J., Wilson, R.B., Lee, R.F., 
Peters, W.D., Brode, R.W., 2005. AERMOD: a dispersion model for industrial source applications. Part I: general model formulation and boundary layer characterization. Journal of Applied Meteorology 44, 682e693. 
Draxler, R.R., 1976. Determination of atmospheric diffusion parameters. Atmospheric Environment 10, 99e105. 
Eckman, R.M., 1994. Re-examination of empirically derived formulas for horizontal diffusion from surface sources. Atmospheric Environment. 28, 265e272. 
Finkelstein, M.M., Jerrett, M., Sears, M.R., 2004. Traf c air pollution and mortality rate advancement periods. American Journal of Epidemiology. 160, 173e177. 
Finn, D., Clawson, K.L., Carter, R.G., Rich, J.D., Eckman, R.M., Perry, S.G., Isakov, V., 
Heist, D.K., 2010. Tracer studies to characterize the effects of roadside noise barriers on near-road pollutant dispersion under varying atmospheric stability conditions. Atmospheric Environment 44, 204e214. 
Gryning, S.E., van Ulden, A.P., Larsen, S., 1983. Dispersion from a ground level source investigated by a K-model. Quarterly Journal of the Royal Meteorological Society 109, 355e364. 
Harrison, R.M., Leung, P.L., Somerville, L., 1999. Analysis of incidence of childhood cancer in the West Midlands of the United Kingdom in relation to the proximity of main roads and petrol stations. Journal of Occupational and Environmental 
Medicine 56, 774e780. 
Heist, D.K., Perry, S.G., Brixey, L.A., 2009. A wind tunnel study of the effect of roadway con gurations on the dispersion of traf c-related pollution. Atmospheric Environment 43, 5101e5111. 
Irwin, J.S., 1983. Estimating plume dispersion: a comparison of several sigma schemes. Journal of Applied Meteorology 22, 92e114. 
Jerrett, M., Burnett, R.T., Pope III, C.A., Krewski, D., Newbold, K.B., Thurston, G., 
Shi, Y., Finkelstein, N., Calle, E.E., Thun, M.J., 2005. Spatial analysis of air pollution and mortality in Los Angeles. Epidemiology 16, 727e736. 
Lee, R.E., Irwin, J.S., 1997. Improving Concentration Measures Used for Evaluating 
Air Quality Models. ETATS-UNIS, American Meteorological Society, Boston, MA. 
McConnell, R., Berhane, K., Yao, L., Jerrett, M., Lurmann, F., Gilliland, F., Kuenzli, N., 
Gauderman, J., Avol, E., Thomas, D., Peters, J., 2006. Traf c, susceptibility, and childhood asthma. Environmental Health Perspectives 114, 766e772. 
Nitta, H., Sato, T., Nakai, S., Maeda, K., Aoki, S., Ono, M., 1993. Respiratory health exposure associated with exposure to automobile exhaust. I. Results of crosssectional studies in 1979, 1982, and 1983. Archives of Environmental Health 
48, 53e58. 
Pearson, R.L., Wachtel, H., Ebi, L., 2000. Distance-weighted traf c density in proximity to a home is a risk factor for leukemia and other childhood cancers. 
Journal of the Air and Waste Management Association 50, 175e180. 
Peters, A., von Klot, S., Heier, M., Trentinaglia, I., Hormann, A., Wichmann, E., 
Lowel, H., 2004. Exposure to traf c and the onset of myocardial infarction. New 
England Journal of Medicine 351, 1721e1730. 
Riediker, M., Cascio, W.F., Griggs, T.R., Herbst, M.C., Bromber, P.A., Neas, L., 
Williams, R., Devlin, R.B., 2004. Particulate matter exposure in cars is associated with cardiovascular effects in healthy, young men. American Journal of Respiratory and Critical Care Medicine 169, 934e940. 
Snyder, M.G., Venkatram, A., Heist, D.K., Perry, S.G., Petersen, W.B., Isakov, V., 2013. 
RLINE: a line source dispersion model for near-surface releases. Atmospheric 
Environment 77, 748e756. 
van Ulden, A.P., 1978. Simple estimates from vertical dispersion from sources near the ground. Atmospheric Environment 12, 2125e2129. 
Venkatram, A., 1982. A semi-empirical method to compute concentrations associated with surface releases in the stable boundary layer. Atmospheric Environment 16, 245e248. 
Venkatram, A., 1992. Vertical dispersion of ground-level releases in the surface boundary layer. Atmospheric Environment 26A, p947e949. 
Venkatram, A., 2008. Computing and displaying model performance statistics. Atmospheric Environment 42, 6862e6868. 
Wilhelm, M., Ritz, B., February 2003. Residential proximity to traf c and adverse birth outcomes in Los Angeles County, California, 1994e1996. Environmental 
Health Perspectives 111, 207e216.