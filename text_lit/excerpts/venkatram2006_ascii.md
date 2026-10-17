=== p.1 === 
Atmospheric Environment 40 (2006) 2401 2408 
Approximating dispersion from a  nite line source 
Akula Venkatrama, , T.W. Horstb aMechanical Engineering, University of California, Riverside, CA 92521, USA bNational Center for Atmospheric Research, Boulder, CO 80303, USA 
Received 2 August 2005; received in revised form 14 December 2005; accepted 14 December 2005 
Abstract 
We examine the basis of the approximation suggested by Calder [1973. On estimating air pollution concentrations from a highway in an oblique wind. Atmospheric Environment 7, 863 868], Luhar and Patil [1989. A general  nite line source model for vehicular pollution prediction. Atmospheric Environment 23, 555 562], and Esplin [1995. Approximate explicit solution to the general line source problem. Atmospheric Environment 29, 1459 1463] for the concentration downwind of a  nite line source when the wind blows at an angle to the source. The Luhar Esplin (LE) approximation is equivalent to replacing the varying source receptor distances in the integral representing the concentration caused by the line source by an effective distance along the wind direction between the receptor and the line source. This approximation performs poorly when the wind approaches a direction parallel to the line source. It can be improved by retaining the effectivedistance approximation only for evaluation of vertical diffusion and approximating the resulting line source integral with the assumption of small cross-wind distance. The resulting Horst Venkatram approximation has much smaller errors than those of the LE approximation for the range of receptor locations considered in this paper. 
r 2006 Elsevier Ltd. All rights reserved. 
Keywords: Line source; Finite line source; Highway dispersion; Area sources; Approximate integrals 
1. Introduction 
The line source is a basic building block of air pollution models. It is generally used to model emissions from roads, the major source of air pollution in urban areas (see, e.g., Benson, 1992). 
In addition, an area source of pollution can be represented as a set of line sources to facilitate the computation of its impact. 
The concentration at a receptor can be calculated by representing the line source as a set of point sources. Because this approach can be demanding of computer resources when calculations are being performed for a large number of line sources, it is convenient to derive an analytical expression for the concentration that accounts for the line source as a whole. 
An exact analytical expression has not been found for the concentration associated with a  nite line source in a wind that is directed at an arbitrary angle to the line source. Esplin (1995) derived a useful approximation that extended Calder s (1973) derivation for an in nite line source to a  nite line source. 
Luhar and 
Patil 
(1989) presented the formulation derived by Esplin (1995), but mistakenly called it an exact solution. This paper 
ARTICLE IN PRESS www.elsevier.com/locate/atmosenv 
1352-2310/$ - see front matter r 2006 Elsevier Ltd. All rights reserved. 
doi:10.1016/j.atmosenv.2005.12.014 
 Corresponding author. 
E-mail addresses: venky@engr.ucr.edu, akula.venkatram@ucr.edu (A. Venkatram). 
 
=== p.2 === 
examines the range of validity of the approximate equation and makes suggestions on how to improve the approximation. Although much of the material presented here is not new, the paper sheds new light on an important component of air pollution models. 
2. Formulation of the dispersion equation 
Fig. 1 illustrates the co-ordinate systems used to derive the expression for concentration. The  nite line source, Y1Y2, lies along the Y-axis of the  xed 
X Y co-ordinate system. If the length of the line source is L, the ordinates of the ends of the source are Y1 and Y 2   Y 1   L. 
The wind blows at an angle y to the normal to the line source. We want to calculate the concentration at a receptor (Xr,Yr) caused by emissions from the line source with an emission rate of q (mass/(timelength)). We  rst represent the line source by a set of point sources of strength q dY. To compute the impact of a point source at Ys, we use a new coordinate system, x y, with its origin at (0,Ys) , and the x-axis along the direction of the mean wind; the x-axis is rotated by an angle y relative to the  xed Xaxis. In this co-ordinate system, the co-ordinates of the receptor (xr,yr) are given by xr   X r cos y    Y r   Y s  sin y, yr    Y r   Y s  cos y   X r sin y. 
 1  
Then, the contribution of the elemental point source to the concentration at (Xr,Yr) is given by dC   q dY s pUsy xr sz xr  exp   y2 r 
2s2 y xr  
! 
, 
(2) assuming that the concentration is given by the 
Gaussian model and the source and the receptor are at ground-level. The following analysis can be easily modi ed for an elevated source or receptor. Then, the concentration due to the point sources along the 
Y-axis from Y1 to Y 2   Y 1   L becomes 
C X r; Y r    
Z Y 1 L 
Y 1 q dY s pUsy xr sz xr  exp   y2 r 
2s2 y xr  
! 
. 
(3) 
Notice that there is no simple way to evaluate the integral in Eq. (3) because both sy and sz depend on xr, which in turn is a function of the variable of integration, Ys. 
The line source integral can approximated by noting that most of the contribution to the integral comes from the region close to yr   0. If we set yr   0 in Eq. (1), we  nd an effective downwind distance, xr, independent of Ys xeff r 
  X r= cos y, 
(4) which Calder (1973) and Esplin (1995) substitute for the variable downwind distance in the line source integral. We see from Fig. 1(a) that this is the distance, AB, from the receptor to the line source along the line that passes through the receptor and is parallel to the wind direction; it is an effective centerline distance from the line source to the receptor. If we evaluate sy and sz at this effective distance, the integral in Eq. (3) can now be 
ARTICLE IN PRESS x 
A yr xr 
Y1 
Ys 
  
U 
Y2 
X 
Y y 
B xr 
(Xr, Yr) 
Y1 
Y2 
A 
B 
U 
(Xr,Yr) 
D 
X 
Y eff 
(a) 
(b) 
Fig. 1. (a) Co-ordinate systems used to calculate contribution of point source at Ys to concentration at (Xr,Yr). The system x y has the x-axis along the mean wind direction, which is at an angle y to the  xed X-axis. (b) The line source is Y1Y2. The segment DY2 is downwind of the receptor at (Xr,Yr). 
 
=== p.3 === 
evaluated to yield 
C X r; Y r    q      
2p p 
U cos yseff z 
 erf u1    erf u2  , 
(5) where erf is the error function and the limits are given by ui    Y r   Y i  cos y   X r sin y 
   p seff y , 
(6) where i   f1; 2g and the superscript  eff  denote the values of sy and sz at the effective distance given by 
Eq. (4). 
The expression for an in nite line source is obtained by setting Y 1    1 and Y 2   1 in 
Eq. (6) to yield Calder s (1973) formula 
C X r; Y r    
    p r q 
U cos yseff z 
. 
(7) 
Notice that the wind direction has two effects. The dilution wind speed becomes U cos y, which is the component of the wind that is normal to the line source. At the same time the vertical and horizontal plume spreads are evaluated at an oblique distance 
Xr/cos y. We note Calder s observation that the concentration given by Eq. (7) is relatively insensitive to the wind direction because the decrease in the normal wind speed, U cos y, is compensated by the increase in the effective sz, which increases with cos y. In fact, if sz grows linearly with downwind distance, the concentration in Eq. (7) becomes independent of the wind direction. 
3. The range of validity of the approximation and suggested modi cations 
Calder (1973) showed that Eq. (7) is an excellent approximation to the values obtained through numerical integration of Eq. (3) for X r5L and wind angles ranging from 0 to 751. Esplin (1995) showed that for a less restrictive set of receptors, 
Eq. (5) was a good approximation to the numerical 
ARTICLE IN PRESS 
Fig. 2. Comparison of exact concentrations with those from the LE and the HV approximations for Y r   500 m. Concentrations have been normalized by the concentration at y   0. 
 
=== p.4 === 
integration for wind angles as large as 751. He points out that the solution  blows up  when y approaches 901 because U cos y in the denominator of Eq. (5) goes to zero in that limit. 
An alternative approximation to the integral in 
Eq. (3) can be obtained by writing the integrand in terms of the variable t   yr= 
   p sy xr , 
C X r; Y r    q 
   p pU 
Z t1 t2 exp  t2  sz xr  cos y   at sin y  dt, 
(8) where a   
   p dsy=dxr, and the limits t1 and t2 correspond Y s   Y 1 and Y s   Y 2 in the expression for yr, Eq. (1), ti    Y r   Y i  cos y   X r sin y 
   p sy xi  
. 
(9) 
Here sy is evaluated at xi   xr  Y s   Y i . As in 
Luhar Esplin (LE), we evaluate the integral by approximating the integrand with its behavior near yr   0 or equivalently t   0. Noting that when yr   0, sz xr    seff z , we can evaluate the integral analytically using the assumption that at sin y5 cos y near t   0 
C X r; Y r    q 
      
2p p 
Useff z cos y 
 erf t1    erf t2  . 
(10) 
This expression is similar to Esplin s Eq. (5). The difference is that sy in the de nitions of t1 and t2 correspond to downwind distances, xr, from the end points Y1 and Y2 of the line to the receptor at 
(Xr,Yr), whereas in Esplin s formulation, the sy in u1 and u2 are evaluated at the effective distance xeff r given by Eq. (4). Thus, the new Eq. (10) evaluates sz at xeff r but allows sy xr  to vary with Ys in the integrand of Eq. (8). 
In general, there will be combinations of receptor location and wind direction for which a segment of the line source will be downwind of the receptor location. This is illustrated in Fig. 1(b) in which the 
ARTICLE IN PRESS 
Fig. 3. Comparison of errors between approximations and exact concentrations for Y r   500 m. 
 
=== p.5 === 
effective downwind distance varies from a positive value given by the distance Y1A to a negative value corresponding to the distance Y2B. The line segment 
Y2D is downwind of the receptor because the downwind distance, xrp0 for this segment. At xr   0, t    1 because sy   0. Thus, we can exclude the line source segment that does not contribute to the concentration at the receptor by setting t    1 when either end of the line source corresponds to xro0. To choose the correct sign for t we note from Eq. (1) that at point D in Fig. 1(b), yr    X r= sin y, where xr   0. Because t   yr= 
   p sy xr , the point D maps to ti    1 for   p=2pyo0, and ti    1 for 0oypp=2, 
(11) where i   1; 2 correspond to the limits of the integral in Eq. (8). To evaluate the integral at these limits recall that erf  1     1. 
The next section compares estimates from the LE approximation with the suggested modi cation, which we refer to as Horst Venkatram (HV) approximation for convenience. 
3.1. Accuracy of approximations 
We consider a line source of length 1000 m placed at Y 1   0:0 and Y 2   1000 m. The receptors are placed at X r   0:01; 0:1; 0:5; and 1 times the length of the source. Yr values are taken to be 0 and 500 m which are at one end and the middle of the source. 
The wind angle ranges from  89.991 to 89.991. 
The exact concentration value is taken to be that obtained by treating the line source as 105 equally spaced point sources and integrating Eq. (3) numerically. The relatively large number of points is required to resolve the plume from each of the point sources when the receptor is close to the line source. 
The results discussed next assume that horizontal and vertical plume spreads are given by the Briggs 
ARTICLE IN PRESS 
Fig. 4. Same as Fig. 2 except that Y r   0 m. 
 
=== p.6 === 
neutral curves (D stability) for urban areas (Briggs, 
1973) sz   0:14x 1   0:0003x  1=2, sy   0:16x 1   0:0004x  1=2, 
 12  where x m  is the downwind distance from the source. The sensitivity of the results to dispersion curves corresponding to other stability classes are discussed later. 
Fig. 2 compares the calculated concentrations, normalized by the exact concentration at y   0, as a function of wind angle for Y r   500 m and several values of 
Xr. 
Because the concentrations for receptors along Y r   500 are symmetric about y   0, the range of wind angles in Fig. 2 is limited to 0 901. We see that at small distances from the line source the concentration is relatively insensitive to the wind angle, as predicted by Calder (1973). 
The range of wind angle for which this is true decreases with increasing Xr. The LE approximation compares well with the exact solution at small distances from the source, but the deviations become large beyond a wind angle that decreases with increasing Xr. The concentrations at larger angles are overpredicted because the horizontal plume spreads evaluated at the effective distances given by Eq. (4) are underestimated at these angles. 
The HV approximation compares well with the exact solution, deviating from it only for wind angles approaching 901. Note that for a linear dependence of sy and sz on downwind distance, the 
HV approximation is very accurate throughout the entire range of wind angles, suggesting that the errors near 901 are caused by the factor cos y in the denominator of Eq. (10). 
Fig. 3 compares the errors for the two approximations as a function of wind angle for the receptor locations of Fig. 2. At downwind distances of 0.01L and 0.1L  L   1000 m , the LE approximation has errors exceeding 1% at wind angles greater than 
60 701, while the HV approximation has errors 
ARTICLE IN PRESS 
Fig. 5. Same as Fig. 3 except that Y r   0 m. 
 
=== p.7 === 
greater than 1% only for angles greater than 801. At distances of 0.5L and L, the errors in both approximations exceed 1% for an increasingly larger range of wind angles, but the errors for the 
HV approximation exceed 1% only for normalized concentrations less than 10 2. 
Fig. 4 shows the concentrations at Y r   0; the concentrations at Y r   1000 m are the mirror image of those in Fig. 4. The LE approximation departs noticeably from the exact solution for moderate to large wind angles, while the HV approximation departs noticeably only for y approaching 7901. 
Fig. 5 shows the corresponding errors of the approximations with respect to the exact solution. 
At distances of 0.01L and 0.1L, both approximations perform well for wind angles between  701 and 51, with the HV approximation having smaller errors than the LE approximation. At larger downwind distances, HV performs much better than 
LE, which has large errors outside the range 
 501oyo51. The errors in the HV approximation generally exceed 1% only for y   7901 or for normalized concentrations less than 10 2. 
Fig. 6 illustrates the dependence of model errors on stability class by showing normalized concentrations and errors for Briggs urban stability classes 
A B and E F at X r   1000 m and Y r   0 m. The errors for class C (not shown) and class E F are similar to those for class D. For class A B, the errors of the HV model are often larger than those for class 
D and comparable to those for the LE model. 
4. Summary and conclusions 
Calder (1973), Luhar and Patil (1989), and Esplin 
(1995) have proposed approximations to the integral that represents the concentration associated with a line source of pollution when the wind is blowing at an angle to the line. We examine the basis of these approximations and show that they are equivalent to replacing the varying distance between the receptor and the point sources on the 
Fig. 6. Effect of stability class on performance of LE and HV approximations to Eq. (3). 
ARTICLE IN PRESS 
 
=== p.8 === 
line by a constant effective distance. This allows for an analytical integration of the line source integral. 
We refer to this as the LE approximation. 
A better approximation can be obtained by retaining the effective distance approximation only for evaluation of vertical diffusion and approximating the resulting line source integral using the assumption of small crosswind distance. The resulting analytical expression, referred to as the HV approximation, performs better than the 
LE approximation over the range of receptor distances and wind angles considered in this paper. The errors in the HV approximation exceed 1% only for wind angles that result in normalized concentrations less than 10 2, and the errors exceed 10% only for concentrations less than 10 3. 
References 
Benson, P.E., 1992. A review of the development and application of the CALINE3 and 4 models. Atmospheric Environment 
26B, 379 390. 
Briggs, G.A., 1973. Diffusion estimation for small emissions. 
ATDL contribution, File No. 79. Air Resources Atmospheric 
Turbulence and Diffusion Laboratory. NOAA, Oakridge, 
Tennessee, 59pp. 
Calder, L.K., 1973. On estimating air pollution concentrations from a highway in an oblique wind. Atmospheric Environment 7, 863 868. 
Esplin, J.G., 1995. Approximate explicit solution to the general line source problem. 
Atmospheric 
Environment 
29, 
1459 1463. 
Luhar, K.A., Patil, R.S., 1989. A general  nite line source model for vehicular pollution prediction. Atmospheric Environment 
23, 555 562. 
ARTICLE IN PRESS