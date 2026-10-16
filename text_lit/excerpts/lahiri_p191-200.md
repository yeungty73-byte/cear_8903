=== p.191 ===
182 7. Empirical Choice of the Block Size 
for a given E E (0, is given by 
o _ 1/4 [2 2] 1/4 1/4 1'3n ,global - n B33/V33 + o(n ). (7.19) 
Next, consider the two-sided distribution function 'P4n(XO) == P(lvn(en-
O)/Tnl S xo), Xo E (0,00). Hall, Horowitz and Jing(1995) give an expansion 
of the MSE of the MBB estimator tP4n (xo; 1') for the case where en = Xn 
and 0 = EX 1 . In this case, they show that the optimal block length for 
estimating the level-2 parameter 'P4n(XO) is of the form 
1'0 = 1'0 (x ) = n 1/5c, (x ) + o(n+1/5) 4n - 4n 0 0 0 (7.20) 
for some constant Co(xo) E (0,00). We refer the interested reader to Hall, 
Horowitz and Jing (1995) for further details in the two-sided case. Thus, one 
needs to use blocks of a smaller order (viz., n 1/5 ) for optimal estimation of 
probabilities assigned to symmetric intervals than those in the asymmetric 
case. 
As pointed out in Chapter 1, the MSE and the optimal block length 1'0 
are population-parameters that are determined by the sampling distribu­
tions of the bootstrap estimators of a level-2 parameter, and therefore, may 
be regarded as level-3 parameters. Thus, a general approach to the estima­
tion of MSE(lf'n(1')) and 1'0 is to apply two rounds of resampling methods 
iteratively. In Sections 7.3 and 7.4, we describe two such general meth­
ods, proposed by Hall, Horowitz and Jing (1995) and Lahiri, Furukawa and 
Lee (2003), respectively. The method proposed by Hall, Horowitz and Jing 
(1995) uses a combination of subs amp ling and bootstrapping the data. The 
other method, proposed by Lahiri, Furukawa and Lee (2003), is based on the 
Jackknife-After-Bootstrap method and it uses a combination of jackknifing 
and bootstrapping the data. In the same vein, one may use two rounds of 
block bootstrapping to estimate the level-3 parameters MSE( If'n (1')) and 
1'0, although properties of this third alternative remain unexplored at this 
time. Estimation methods tailored to estimate the optimal block size for a 
specific functional are also known. For the case of the variance functional, 
Biihlmann and Kiinsch (1999b) propose some novel plug-in estimators of 
the optional block length for block bootstrap variance estimation and es­
tablish their convergence rates. For a more direct plug-in method in the 
variance functional case, see Politis and White (2003). They employ the 
"flat-top" kernel method of Politis and Romano (1995) to estimate the rel­
evant population parameters in the leading term of the optimal block size 
given by Corollary 7.1 above. 
7.3 A Method Based on Subsampling 
In this section, we describe the Hall, Horowitz and Jing (1995) method for 
choosing the theoretical optimal block size. For concreteness, suppose that 
182 7. Rapirical Choice of the Block Sia 
for a given  & (0, 1. is glven by 
i 2 global 
sider the Liwa-sided distribution function aq (zo) = £(y 58 — 
= (0.50}. Hall, Horowitz and Jing{1995) give an expansion 
of lio MSF of the MIS xcimatan (ras) or the ons whose, — 
and 8 — KX. Tn this case, they show thas. the optimal block length for 
estituating vhe vel 2 parser vane) is of the lem 
Cala} + oi 14%) (7.20) 
for some constant Cio} = (0,06). Wo refer Lhe interested reader Lo Toll 
Horowitz and fing Thus, ane 
fh = Elin) — a 
1995} for Burtlier detail ln he Lvo-sided ¢ aves Lu vise blocks of a smaller ardor {iz., n'/%} for aptimal escimation of 
prohubilitics assigned fo symmetric itcrmls Ue those in Lhe try metric, 
As pointed oul iu Chapter 1, the MSF. and the apcimil block lengrh 74 
ana papnlation-parameters tht arc deteruined by vhe sampling distribu- Lions of the bootsLray extiuators of & levek-2 parameter, and therefore, may 
be regarded os level-3 piramrars. This, i genecal approach Lo the estin- 
tion of MSE(3, (£1) aud Is lo apply lwo rounds of resampling meunds ilerutively, Tn Sections 7.3 and 7.4, we describe tyeo uch general mech- 
od, proposed by Hall, Horowitz ind Jing (1965) and Lidirt, Furukawa and 
Lee {2003}, respoctively. The melliod proposed by Hall, Torowicz and Jing 
{1995} wes conbination of subsampling and bootstrapping the data. Tha other method, propsed by La hits, Firnkawa and |oe {2003}, is based on the 
Jct After-Bootstrap method wal it vies 4 combustion of jackkuifing 
and bootstrapping the data. In the same vein. one may use two rownds of 
blocks baorstrapping to estimate the level 3 parameters MSI, (8) snd 
£1, slough properties vf this third alternative remain unexplored at this time. Estimation wethods tailed to estimate the optimal block size for a 
speific functional are wo known, For the eas of the variance finotional 
Dithdmaun sad Kish (1999h] propuse some novel plug-in ctimators of the optional block length lor block hoatserap variance estimation wn es 
tablish their convergence rates. For snore direct. plugin method in he 
variance functional case, see Dolls and White (2003). They emplay the “Hat-top” keel tethod of Politis and Remo (1965) to estimate the rel 
evant. popmlation peamesers in the lod torus of the uptinasl block size 
given by Corollary 7.1 above. 
7.3 A Method Based on Subsanpling 
To is sectiow, we doseribi Lie Tall, Horowitz and Jing (1995) method for 
choosing th theoretical optimal Block size. For concretancss, suppose thay 
=== p.192 ===
7.3 A Method Based on Subsampling 183 
CPn(£) denotes the MBB estimator of the level-2 parameter 'Pn, based on 
blocks of length £, where n is the sample size. Furthermore, suppose that 
the MSE of CPn (£) admits an expansion of the form 
MSE(CPn(£)) = an [Ctn-1£r + C2£-2] (1 + 0(1)) as n --+ 00 (7.21) 
for some constants C 1,C2 E (0,00), r E N, and for some sequence 
of positive real numbers, over a suitable set In C N of block sizes. We shall 
1 1 + assume that the set In contains the set [n r+2 -€, n r+2 €] for some small 
E E (0,1). Next, define the optimal block length by 
== argmin{ MSE(CPn(£)) : l E In} . (7.22) 
Note that by (7.21) and (7.22), the optimal block length is of the order 
1 
n r +2 • To define the Hall, Horowitz and Jing (1995) estimator of the theo-
retical optimal block length we proceed as follows. Let m == mn be a 
sequence of real numbers satisfying 
(7.23) 
Consider the subsamples Xi,m == (Xi"'" X Hm - 1), i = 1, ... , n - m + 1 
of length m. Let 'Pm denote the level-2 parameter 'Pn at n = m. For each 
i = 1, ... , n - m + 1, let CPm,i(£) be the MBB estimator of 'Pm obtained by 
resampling blocks of length £ from the m observations Xi,m' Next define 
the subsampling estimator of MSE(CPm(£)), the mean squared error of the 
MBB estimator of the level-2 parameter 'Pm based on a sample of size m, 
as 
____ n-m+1 2 
MSEm(£) = (n - m + 1)-1 L [CPm,i(£) - , (7.24) 
i=1 
where is a plausible pilot block size. Let 
(7.25) 
where we employ the set Jm (not In) to define Then, is an estimator 
of the theoretical optimal block length when the sample size is m. We need 
to rescale this initial estimator to get an estimator of of (7.22). Since 
the optimal block length in (7.22) is of the order W.!-2, the right scaling 
factor here is [n/m] r.!-2. The Hall, Horowitz and Jing (1995) estimator of 
is given by 
= . [n/m] r.!-2 . (7.26) 
Note that the Hall, Horowitz and Jing (1995) estimation method is ap­
plicable quite generally, requiring only that the MSE of the bootstrap es­
timator has (an expansion of) the form (7.21) for some r 1 and that the 
73 A Mithod Bae in Sobwnmpling 183 
248) denotes be MBB eslimalor of the lovel-2 parameter ya. biased on 
blocks of length ¢. where n is the sample size. Furthermore, suppase that 
che MSE of $a (£} adits an expansion of Le form 
M SE(2 6) = ua [Cun |b alll) as m— oe (221) 
Tor some constants Cy, Ca € (0. 30} r € H, und for some sequence {a} was 
of pasitive real numbers, aver a suitable set J, © K of black sizes. We shall 
assume that the sot J, contains the we fn 2 ATH for some swall 
£0, 1}. Nese, dofine the optimal black length & by 
= azn MSE(20 (61): # 7, } (G22) 
Note tut by (7.21) wud { 2). he ppiusal block length £] is of he order 
277. To defiue the Tall, Movowits: aud Tay (1995) estimator of the tieo- 
retical optimal block lengeh £8, we proceed as follows. Let m = my. he a suquence of roal mmbers satisfying 
f mbm ha ofl) ae nooo 72) 
Clousider the subsamples Xi = (Xs, Xp mca) i= Ln —m +1 
of length 1. Let gy, denole Lhe level-2 parameter gn ak a - mr. For each i 11, Tot Gas (6) be the MBE cstimacor of 2g obtained by 
resampling blocks of length £ from the m obscreutions i. Net define 
Lie subssmpling estimator of MSEp,s(#)), Lie wan squared error of he MBE estimator of the level-2 parameter a based an a sample of size oi, 
3 [mtn aie)” (2.21 MSE 4) — fr —m +1)” 
where £) is i plansibles pilot block size. Tet 
#5, = ona (§E(6) £€ Tn) (7.25) 
where we employ the seu Jy nou Fy) w define 2, Then, €2, is an estimator 
oF the theorcrieal optimal black Iength when the sample size is m. We need Ww rescale (his Initial estimator To got an estiwator of £9 of (7.22). Since 
the optimal block length £9 in (7.22) is of the order n™ the righ! sealing 
Factor hore is nfm 5. The Hall, Horowitz and Jing {1995} estimator of 
£9 ix given by 
n= 
Nore: thas tke Hall, Horowitz and Jing, (1995) estimation method is ap- plicable aire generally, requiring only thas the MSH of the bootstrap ex 
timalor has fan expansion of} he form (7.21} for some 7 2 1 amd that Lie 
By Ind #5 (7.26) 
=== p.193 ===
184 7. Empirical Choice of the Block Size 
subsampling estimator MSEmU!) of MSE(CPmU!)) converges in some suit­
able sense, say, in probability. In particular, the method is applicable even 
without an explicit expression for the constants C 1 and C2 in (7.21). Sim­
ilarly, the method can be applied when a block bootstrap method other 
than the MBB is employed. A set of sufficient conditions for the consis­
tency of the subsampling estimator MSEm(.e) are that the series {XihEZ 
is stationary and has an absolutely summable strong mixing coefficient. 
From the description of the method, it is clear that accuracy of the Hall, 
Horowitz and Jing (1995) method depends on the choices of the subsam­
pling parameter m and the pilot block size The optimal order of m is 
unknown at this stage. However, for the other smoothing parameter, viz., 
the pilot block size Hall, Horowitz and Jing (1995) suggest a way to 
reduce the effect of on the optimal block length estimator of (7.26). 
To reduce the effect of they suggest iterating the main steps of the 
algorithm, by replacing the pilot block size with the estimated value 
for the second iteration, and repeating this process until convergence. 
However, convergence of this iterative scheme is not guaranteed (see the 
numerical example below). 
We now describe the results of a small simulation study on finite sample 
properties of the Hall, Horowitz and Jing (1995) method. We consider the 
time series model 
(7.27) 
where {EihEZ is a sequence of iid random variables with common distri­
bution (X2 (1) - 1), the centered Chi-squared distribution with one degree 
of freedom. Thus, EEl = 0 and = 2. We took the level-l parameter () 
as EX 1 , and the estimator On as On = Xn, the sample mean with sample 
size n = 125. The level-2 parameters of interest are given by (cf. (7.3) and 
(7.4) ) 
and 
'P3n P ( - ()) ::; 0) 
P( On ::; ()) . 
(7.28) 
(7.29) 
True values of 'P2n and 'P3n were found by 20,000 simulation runs. These 
are given by 'P2n = 3.984 and 'P3n = .5226. 
To find the theoretical optimal block lengths for 'P2n and 'P3n , we applied 
the MBB method to generate block bootstrap estimators of the level-2 
parameters 'P2n and 'P3n with several values of the block length .e. Table 7.1 
below gives the expected value (Mean), the bias, the standard deviation 
(SD) and the MSE's of the MBB estimators based on 1000 simulation runs. 
From the table, it is evident that the optimal block lengths for estimating 
'P2n and 'P3n are respectively given by = 3 and .egn = 2. Next the 
184 7. Dmpirical Choire of the Burk Sive 
subeaupling estimator SE () of MSF({m (5) converges in some snit- able sense, sa, in probability. In particular, the merhod is applicable even without an cspliek expression for th constants Cy snd Cy in (7.21). Sim- 
ilacly, Ue method can be appliod when a block bootstrap method ather than the MBE i employed. A set of sufficient conditions for the consis 
tency of the sbsatpling estimator MSE, {£) are that the series {1X Jics 
35 staliauary sd has an absolutely sunmable strong mixing coefficient 
From the: description of the method, it is clear that acenracy of the Tall, 
oowit aud Jing (1995) method depends on Lhe choices of the subsam- pling parameter 1 and the pilot. blak size £4. The optimal arder of om is 
known af this stage. However, for the other smoothing parameter, vie. the pilot black size £, Hall, Horowit and -ling (1995) susgost a way ta 
reduce the affect of £5 on the optimal block Teugth estimasor £) of (7.26). 
To vednee the effect of €), (bey suggest berating tie main steps of the 
algorithm, by replacing the pilot Hack size £, with the estimated value 
£8 for the second eration, snd repeacing (bis process uli convergence. However, convergenes of this ireracive scheme: is ot guaranteed (soc the 
mmerical exaple below). 
We now describe ube rosulis of a swall siulation study on finite sample properties of the all. Horowitz sad Jing {1995} method. We consider the 
tinue series mode] 
Xy=le le 1)ivVe ick (727) 
where {e}ice is a sequence of lid random varishles with common distri 
bcion (x21) ~ 1), the centered Chi-squared distribution with one degroc 
of freedom. ‘Ths. Fe, — (hand Be? = 2. We took the level-1 parameter 
i EX, and sae estimicor fi, wd, — X +. The sample mean with sample 
size 10 — 125. The level-2 parameters ul interest re given by (cf. (7.3) and (74) 
and 
ld, pan = p(YH=0) an ( es 
— Plh.<8) (7.200 
“True values of gon and a wire found by 20,000 simulation nuns. ‘hese 
axe given by ou, — 1.984 and ga, 6 
To fine the: theoretical optimal block leg hs for gs, and i. , we applied the MBB method to gencrate block hoatstrop eslimators of lhe level 2 
puarsmeters gz nd a, wills several values of the black length £. Table 7.1 
below gives the expected value (Mean), Lhe bias, the standard deviarion (SD) snd the MSE of the MIE estimators based on 1000 simulation rus. 
From the table, if. is evident thal the optimal block lengths for cstimaling 
#1n fad gay are sospoccively given by 6, — 3 aud £), = 2 Next the 
=== p.194 ===
7.3 A Method Based on Subsampling 185 
subsampling-based method of Hall, Horowitz and Jing (1995) was applied 
to select an optional block size empirically. We chose the subs ample size 
m = 30, and the pilot block size parameter t'kn = 5 for both 'P2n and 'P3n. 
Thus, for k = 1,2, the MSE estimator MsEm(t') of (7.24) for the level-2 
parameter 'Pkn is now evaluated by resampling overlapping blocks of size t' 
from each of the 96 (= 125 - 30 + 1) overlapping subsamples of size m = 30 
and then computing the MBB estimators tpkm,i(t') (say) of 'Pkn for the ith 
subsample, for i = 1, ... ,96. The centering value tpkn(t'kn) in MsEm(t') is 
computed using the full sample of size n = 125, with t'kn = 5 for both k. 
All bootstrap estimates (including those related to Table 7.2 below) were 
evaluated using 800 Monte-Carlo replicates. 
TABLE 7.1. Determination of the true optimal block sizes for MBB estimation 
of the level-2 parameters 'P2n and 'P3n of (7.28) and (7.29) for model (7.27). The 
results are based on 1000 simulation runs. An asterisk(*) denotes the minimun 
MSE value for a functional. 
(a) Variance Estimation 
L Mean Bias SD MSE 
1 1.947 -2.037 0.705 4.645 
2 2.902 -1.082 1.089 2.358 
3 3.204 -0.780 1.244 2.157* 
4 3.320 -0.664 1.334 2.221 
5 3.394 -0.590 1.412 2.341 
6 3.437 -0.547 1.482 2.497 
7 3.452 -0.532 1.542 2.660 
8 3.460 -0.524 1.594 2.814 
9 3.460 -0.524 1.648 2.990 
10 3.469 -0.515 1.713 3.198 
(b) Distribution Function Estimation 
L E.phi Bias SD MSE 
1 0.5099 -0.0126 0.0136 0.000345 
2 0.5132 -0.0094 0.0132 0.000262* 
3 0.5127 -0.0099 0.0142 0.000299 
4 0.5136 -0.0089 0.0139 0.000272 
5 0.5123 -0.0103 0.0144 0.000313 
6 0.5125 -0.0100 0.0149 0.000322 
7 0.5125 -0.0100 0.0150 0.000324 
8 0.5121 -0.0105 0.0154 0.000347 
9 0.5123 -0.0103 0.0157 0.000352 
10 0.5103 -0.0122 0.0164 0.000419 
7.8 A Method Based on Subsminpling 183 
subsssnupling based method of Lal), Horowitz aud Jing (1995) wes applied to select sn pptional blark size empirically. We chose the subsample size src= i) ne the pilot block sice parameter £5, — 5 for both sa snd wae 
Thus, for k = 1.2, the MSE estimator MSE (6 of (7.21) for Whe lovel-2 PATSIEET ie is ow calunted by resampling overlapping blocks of size ¢ 
frou ech of the 96 (— 125— 30+ 1} overlapping subsuples of size i — 30 
aud then computing the MBB estimators yma{¢) (505) of an or the ith 
subsample, far i = 1,06. The conrering value yn (£3, } in M8Fw() is 
computed using the Dull sumple of size yn — 123, with £4, — 5 for both k. 
All haotstrap cstimates (including tiose related 10 Table 7.2 below) wore cvaluatod using 500 Monte-Carlo replicaces. 
TABLE 7.1. Determination of the tric optimal block sizes for MER estimation of tho levol-2 pasaneters io and ea, of (7.28) and {1.207 fur model (7.97). Uo renin sessed on 1000 imalation Tugs. An wnterink(¥) denotes the mininon MSE value for » functions] 
Ta} Variance Estouation 
L Mean Bias SD MSE 
T 1e7 0a 0s 1645 
2 2002 L082 1.080 2,358 
3 amd 0am 1284 2.157 
4 Ba 0664 Lad 2.221 
5 330 aso L412 2341 
6 RAN 087 14% 2.407 
vooadm —052 law 2.660 
s 3400 amd 150 2814 
9 dey BM 16a 2, 
Wo 2460 05S L718 $198 
{b) Distribution Function Bstimalion 
L Eph Tins SD Mi 
T 05000 001% 0036 D003 
2 OAR 000M 0012 00002627 
305120 0099 0.012 0.000299 
4 03136 0008 00139 0.000272 
5 05125 —0003 00144 0.00031 
605125 —G0100 00149 0000322 
705125 0D 0.0150 0.000324 
& 05121 —00MG 00164 0.000347 
9 05123-0013 00157 0000352 
10 05108 0.0122 00161 0.00019 
=== p.195 ===
186 7. Empirical Choice of the Block Size 
Table 7.2 gives the frequency distribution of the optimal block size esti­
mator for 'Pkn, computed by formula (7.26) using 500 simulation runs. 
As in Hall, Horowitz and Jing (1995), in this simulation study also, the 
optimal block size estimators converged after a couple of iterations in a 
majority of the cases. However, in some instances, there was a circular 
behavior of the estimated optimal block size in successive iterations (e.g., 
the initial value 5 led to 8 which led to 3 and then, 3 led back to 5). The 
frequency of such cases is given under the value -1. This problem ap­
peared to be more prevalent for distribution function estimation (i.e., for 
'P3n of (7.29)) than for variance estimation (i.e., for 'P2n of (7.28)). In such 
a situation, one may pick a value of (from the set of all optimal block 
lengths in different iterations) that corresponds to the minimum estimated 
MsE m (1!). 
Parts (a) and (b) of Table 7.2 show that for both level-2 parameters 
'P2n and 'P3n, the estimated optimal block sizes have a pronounced mode 
at the true optional block sizes, i.e., at £gn = 3 for 'P2n and at = 2 
for 'P3n. Furthermore, the distribution of the estimated optimal block size 
for variance estimation has a longer right tail compared to that for the 
distribution function estimation. However, the performance of this method 
improves as the sample size n increases. See Hall, Horowitz and Jing (1995) 
for further numerical examples and discussions. 
TABLE 7.2. Frequency distribution of the optimal block sizes selected by the 
Hall, Horowitz and Jing (1995) method for model (7.27) with n = 125, m = 30, 
and initial block size Cion = 5, k = 1,2. Results are based on 500 simulation runs. 
The value -1 of k = 1,2, corresponds to the cases where the iterations of 
the method failed to converge. 
(a) Variance Estimation 
'0 
C2n -1 2 3 5 7 9 10 12 14 15 17 19 21 
Freq. 35 137 200 63 18 12 13 8 6 2 3 1 2 
(b) Distribution Function Estimation 
'0 
C3n -1 2 3 4 6 7 9 10 12 13 
Freq. 137 276 50 5 7 13 8 1 2 1 
7.4 A Nonparametric Plug-in Method 
In this section, we describe a plug-in method for selecting the optimal 
block length based on a recent work of Lahiri, Furukawa and Lee (2003). 
The plug-in method estimates the leading term in the first-order expan­
sion of the optimal block length using a res amp ling method, and does 
not require an explicit expression for the level-3 population parameters. 
18 7. Gapicical Choice of the Hock Sie 
Tible 7.2 gives the frequency distribution of the oplial block sie esti- 
miator 8, for sop. computed by formula (7.267 using 500 simulation runs. 
As in Hall, Horowitz and Jing (1995), in this simulation study also. lhe 
primal block size estimators converged after 5 couple of tlerations in a 
majorily of the cases, Tluwever, in some instances, Uhere was a eirenlar 
hehavior of the estimated optimal block sie in snecossive erations (e.g. 
the initial value 5 Jed Lo § which led Lo 3 and then, 3 Ted back to 5). The 
Irequency of such casos is given under the value - 1. This problem ap- 
peared to be move presulent. for distribution function estimation (Le. for 
5a of {7.293} than for variance estimation (i.e. lor yn of (7.283). In such 
& situation, one may pick a value of £, (Irom the sel of all optimal block 
lengrhs in diferent iterations] that cormespands to the minimum estimated 
MEE (4) Parts (a) and (h) of Table 7.2 shaw that for both level-2 parameters 
pun andl 74, the estimated optimal black sizes have n prononmeed node 
ab the Lruc vptional Uock sizes, Lc. ab 8, = 3 [or 20 and al &, = 2 
for ogq. Furthermore, the distribmtion of the estimated oprimal block size 
for wariance estination bas a longer right Lal compared wo hal for lie 
distribution [unetion eslimation. Ilowever, the peclormance of Lhis method 
improves as the sample size » increases. Soe Hall, Horowitz and Jing {19951 
for farther nomerical examples and discussions. 
TABLE 7.2. Frequency distribution of the optimal block shes sclected hy thes Halt, Horowitz and Jing (1995) coethod for mods (7.27) with = 125, m — 30, nel niin Block size Fy, = 5, k == 1,2. Usults sxe basesd un 500 simuiation runs The vile —1 of &,, k = L,2, comesponds to the cases where the iterations of 
the method faliod 10 converge. 
Ta Variance Fatman 
8, -1 2 an 9 1" Fea. 35 1H 20 8 iE 6 51 2 
{b) Distribution Function Estimation 
fH, -1 Frog 197 
7.4 A Nonparametric Plug-in Method 
Ta this section, we describe « phig-in method for seleccing Lhe optimal 
block leugth based on» recent worl of Lahiri, Fornkawia and Lec: (2003) “he phig-in method cssimates che leading evn in the first-order expan 
sion of the apsimal block length using a resampling method, and does 
wot require an explicit expression for the level-3 population parameters
=== p.196 ===
7.4 A Nonparametric Plug-in Method 187 
In Section 7.4.1, we describe the motivation and basic construction of the 
plug-in estimator and in Section 7.4.2, we describe estimation of the level-3 
parameter associated with the bias part of the block bootstrap estima­
tors. Estimation of the level-3 parameter associated with the variance part 
employ the Jackknife-After-Bootstrap (JAB) method of Efron (1992) and 
Lahiri (2002a). In Section 7.4.3, we describe the JAB method for dependent 
data. The nonparametric plug-in estimators of the optimal block lengths 
are presented in Section 7.4.4. Some finite sample results are given in Sec­
tion 7.4.5. In all of Section 7.4, we restrict attention to the optimal block 
lengths for the MBB method. 
7.4.1 Motivation 
Let 'Pn be a level-2 parameter of interest and let <Pn(e) be a block bootstrap 
estimator of 'Pn based on blocks of length £. From the discussion of Section 
7.2, it follows that under suitable regularity conditions, the variance of 
<Pn (£) and the bias of <Pn (£) admit expansions of the form 
(7.30) 
and 
(7.31) 
for some population parameters B E JR, v E (0, (0) and for some known 
constants a E (0,00), r E N. For example, for the bias and variance func­
tionals 'Pn = 'PIn, 'P2n, r = 1, and a = 1, while for the distribution function 
(at a given point xo) 'Pn = 'P3n(XO) with Ixol =1= 1, r = 2 and a = 1/2. In 
this case, the MSE-optimal block size == is given by 
o (2B2 ) rt2 1 ( ) 
£n = rv nr+2 1 + 0(1) . (7.32) 
Like any other plug-in method, the nonparametric plug-in method focuses 
2 _1_ 1 
on the leading term (2;; ) r+2 n r+2 but estimates the level-3 parameters B 
and v nonparametrically, as follows. Note that from (7.30) and (7.31), we 
have 
lim (n-l£r)-ln2a Var(<pn(£)) = V 
n--->oo 
(7.33) 
and 
lim £. na Bias(<pn(£)) = B . 
n--->oo 
(7.34) 
This suggests that consistent estimators of v and B may be derived if we can 
estimate Var(<pn(£)) and Bias(<pn(£)) consistently. Let YARn and BiASn be 
nonparametric estimators of Yare <Pn (£)) and Bias( <Pn (£)), respectively, that 
are consistent in the following sense: 
YARn 1 
Var(<pn(£I)) P 
as (7.35) 
TA A Nonparsnetric Flagein Mohod 187 
In Section 7.4.1, we describe the motivation snd basic construction of the Plugin estimator and in Section 7.4.2, we doseribe estimation of the level. 
parameter swsocisted with che bias pact of Lhe blork bootstrap celima- tars. Ksrimarion of the Ievel-3 parameter associated with the varianes part 
employ the Fackknile-Afier-Bootstap (TAI) method of Hiren (1992) and Lahiri (20022). Tn Section 7.1.3, we describe the TAT mellind for dependent 
dati. ‘he nonparametric phig-in cstimatars of the optimal block lengths 
are presented in Section 7.4.4. Soue finite sample roms are given in Sec- tion 7.4.3. In all of Soccion 7.1, we restrict suwntiou to the optimal block 
Lenguhs for the MBE method 
7.4.0 Motivation 
Tet pu bie a level-2 parameter of interest and 1st Gl) be a black bootstrap estimator of 42, based om blocks of length £. From the discnssion of Section 
7.2, iL follows thal under suitable regularity conditions, The variance of 
Zai£) and chi bites of £0 {6 admit expansions of the form 
r) (7.30) 1% Var{@ei6)) = on | ofn” 
sand 
Bis (2,07) = BET + oi) (r.31) 
for some populacion pacametcrs B ¢ Rv & (0,00) and for some known constants a & (0,20). r & MN. For example, for the hiss and variance fun 
Giouals 7 — uns ze, 7 — Land i — 1, sehile for the distribulion function (at 2 given POT 20) wn = ua (va) with 25 # Lr =2 and a= 1/2. In 
this ease, the MSIE optimal block size £4 = £2150, is siven by 
(+oln (7.32) 
Like any other plug-in method, he nonparametric plug-in method Heuses 
on the loading term (25°) 77 n+*2 but estimates the Ivel-§ parameters I 
folloses. Note that from (7.30) and (7.31), we and & nonparsmetrically, 
have Tim (n=l Ln Var (a0) — v (733) 
and 
li £ - 1" Bias it) = B 34 
This suggests that consistent estimaLors of v and 5 may be derived if we vau 
estimate Var(@, (£1) and Bias(q (€)) eomsistoncly. Lot VAR, and BIAS, be 
nompirametric esrimors of View(s, (¢)) ind Diss{shu (4), respectively, hal. 
ore consistent in the lollowing suse: 
Valk, jl nm (7.35) Var [nt]
=== p.197 ===
188 7. Empirical Choice of the Block Size 
and 
(7.36) 
along some suitable sequence {l\} == {.e1n}n;?:1. 
Then, using (7.33) and (7.34), we define estimators of the parameters v 
and Bas 
(7.37) 
and 
(7.38) 
The nonparametric plug-in estimator of the optimal block length is 
then given by replacing the level-3 parameters v and B in the leading term 
in (7.32) by the above estimators, i.e., by 
(7.39) 
It is clear that the performance of the estimator depends on the se­
quence {.e1n}n>1, on the level-2 parameter <Pn, and on the basic estimators 
YARn and mAs n employed in the construction of vn and En in (7.37) and 
(7.38), respectively. In the next section we describe the plug-in method of 
Lahiri, Furukawa and Lee (2003) who used the JAB method for estimating 
Var(<'on(.e)) and constructed an estimator of Bias(<,On(.e)) by combining two 
block bootstrap estimators suitably. The use of these basic estimators were 
prompted by considerations regarding computational efficacy and accuracy 
of the proposed plug-in method. As explained below, the JAB variance 
estimator has some computational advantage over other common resam­
pIing methods in that the JAB variance estimator can be computed by 
reusing the block bootstrap resamples used in the Monte-Carlo evaluation 
of <'on (.e1), and thus, do not involve iterated levels of resampling. Similarly, 
the bias estimator proposed in Lahiri, Furukawa and Lee (2003) also in­
volves a single level of resampling. In the section below, we describe further 
details of the construction. 
7.4.2 The Bias Estimator 
For constructing the bias estimator, we begin with relation (7.31), which 
gives an asymptotic representation for the bias part of the bootstrap esti­
mator <,On (£) and may be rewritten as 
(7.40) 
188 7. Ppirieal Choire of the lock Sia 
and 
7.36) 
along some smitable sequence (£1) = {£1 “Then, wsiag (7.58) and (7.34), wo define astimarors of the paraueters nd IF as 
(7.37) 
aud 
By — Bui 3 — wt BIAS, 6 7.39) 
9 of the optimal block length £3 Is when given by replacing he level-3 parameters v and B in the leading term 
in (7.32) by the above estimators, i.c., hy 
The nonparametric plug-in estimator £ 
4 7.39) 
It is clear hae the performance of the estimator & depends on the so- 
ence {Juz om the level-2 parameter i, and on the basic estimators 
VAR, and BI8S,, employed in the construction of , and B, in {7.37} and 
(7.38), respectively. Tu (he next seclion we describe the plug-in method of Lnhirs, Kurukwa and Lee (2003) who used the JAIS method for estimating 
Velo £1) snd constencted an estimator of Biss{u(£)) by combining two 
block bodteurap estimators suitably. The use of these basic esLimators were prompted by considerations regarding computational eficacy and acnracy 
of the proposal plug-in method. As explained below, the JAB variance 
estimator hiss some computational advansage peer other eomibn rosam- pling methods in that the JAD variance estimator can be compited by 
reusing the block bovtsurap resamples used in uhe Monte Carlo evaluation of iu (61). aud thus, do not involve iterated levels of resampling. Similarly. 
the bis estimator proposed in Lair, Firnkews and Loo (2003) alo in 
volves 4 single level of vessnpling. Iu Lhe section below, we describe hurLher 
details of the construction. 
7.4.2 The Bias Estimator 
For constructing te bios estimator, we begin with relation (7.31), which 
gives am wsympiotic. representation for the bins part of Lhe bostslrap esti 
10 $eif) and may be rowritien as 
Egult) = gut Sp toln 6) es nooo (7.40) TE
=== p.198 ===
7.4 A Nonparametric Plug-in Method 189 
If (7.40) holds for the sequences {C 1} == {C 1n }n>1 and {2Cd == {2C1n }n>1, - -
then we may combine the corresponding expansions to conclude that 
E[<pn(C1) - <p n(2C d] 
[{ 'Pn + + o(n-a C11)} - {'Pn + + o(n-a {lll)}] 
B --+ o(n-a r 1) as n --7 ()() • (7.41) 2naC1 1 
This suggests that a consistent estimator of Bias(cpn({ld) satisfying (7.36) 
may be constructed as 
(7.42) 
1 
Indeed, if the optimal order of the block length for estimating 'Pn is n r+2 (cf. 
(7.32)), then by Cauchy-Schwarz inequality, it follows that for any sequence 
{e1} = {{lln}n>l satisfying the requirement 
1 
1 «C 1 «n r +2 as n --7 ()() , (7.43) 
BIAS n is consistent. A specific choice of {{lln}n>l will be suggested in 
Section 7.4.4 for the plug-in estimator of (7.39). Note that, as pointed 
out earlier, the estimator BIAS n is based on only two block bootstrap 
estimator of 'Pn and may be computed using only one level of resampling. 
In the next section, we describe the JAB method for dependent data. 
Readers familiar with the method may skip this section and proceed to 
Section 7.4.4. 
7.4.3 The JAB Variance Estimator 
The JAB method was proposed by Efron (1992) for assessing accuracy of 
bootstrap estimators based on the IID bootstrap method for independent 
data. A modified version of the method for block bootstrap estimators 
in the case of dependent data was proposed by Lahiri (2002a). The JAB 
method for dependent data applies a version of the block jackknife method 
to a block bootstrap estimator. For the sake of completeness, first we briefly 
describe the block jackknife method. 
Let Xn = {Xl, ... , Xn} be the observations and let "Yn == tn(Xn) be an 
estimator of a level-1 parameter of interest 'I. The block jackknife method 
systematically deletes blocks of consecutive observations to define the jack­
knife copies (called the block jackknife point values) of "Yn and combines 
these to produce estimators of the bias and the variance of "Yn. Like the 
block bootstrap methods, different versions of the block jackknife method, 
such as, overlapping, nonoverlapping, and weighted block jackknife meth­
ods have been proposed in the literature (cf. Kiinsch (1989), Liu and Singh 
7.4 A Nonpssametric Plug-in Muthod 18% 
IE 7.40) holds for the sequences {£1} = {fpbnz and {24} = (2600) 000 
ven we way combine he Corresponding cxpansions to conclude that 
Bult} = eniz)] 
- [= sm +otn oi = {ue Shain i} 
n 
pres “a(n 
This suggests that a consistent cstimatar of Bins(Zu(6: J) satisfying 
may be constricted ws 
BIAS. = TAK. (01) = 205.001) — i261) (42) 
Indeed, if rhe optimal order of the block length for estimating i. wn 77 (cl. 
(7.82)). then by Cauchy-Schwar inequsliy, io follows bat for uy sequence {61] = {£1n}win sotisfying the requirement 
lab anid: as noe, (7.43 
BIAS, is consistent. A specific choice of {£1 baz will be suggested in 
Section 744 for the plug-in estimuor & of (7.30). Kote thas, as pointed 
aut earlier, the estimator BIAS, is based on only two block bootstrap estimator of 5, aud may be computed using only one level of resampling Tn the next section, we describe the JAS method for dependent. dats. Readers familiar with the method may skip this section sud proceed to Sevlion 7.4.4 
7.4.3 the JAD Variance 
The JAB wiethod was proposed by Giron (1962) lor assessing acouracy of 
boatsteap estimatars based on the HID bootstrap method for independent 
dati. A modified version of the method for black bootstrap estimators 
in the vase of dependent data was proposed by Labi (20023). The JAR mathad for dependent data applics a wrsion of the block jackknife method 
0.1 block hontstrap cstimarar. Far the sak of complereness, frst we briclly 
xibe the block jackknife method. Lot &, = {X1.-.-, Xa} be Lhe abservaions and lot 4, = 7.) be an 
extisator of a level-| pavameser of terest ‘lhe blovk jackkuife method 
systematically deletes blocks of oomscentive observations 10 define the jack- kill: copies (called Lhe block ackknife point vabues) of 4; and combines 
these to produce estimawors of the bis and the variance of 4. Like the 
blods bootstrap methods, different versions of the block jackknife merhod such as, overlapping, nonoverlapping. and weighted black jackknife meth- 
ads have been proposed in the ilerature (ef. Kiinsch { 1989). in sud Singh 
stimator 
=== p.199 ===
190 7. Empirical Choice of the Block Size 
(1992)). Here we describe the overlapping version of the block jackknife or 
the moving blocks jackknife (MBJ) of Kiinsch (1989) and Liu and Singh 
(1992). (Like the term "MBB," the term MBJ was also introduced by Liu 
and Singh (1992)). Let m == mn be a sequence of integers such that m goes 
to infinity but at a rate slower than n, i.e., 
(7.44) 
Here m denotes the number of observations (or the size of the block) to 
be deleted for defining the MBJ point values. For i = 1, ... ,n - m + 1, let 
Xn,i = Xn \ {Xi, ... ,Xi+m-d denote the set of observations after the block 
{Xi, ... , Xi+m- d of size m has been deleted from X n. Then, the ith MEJ 
point value is defined as 
= tn-m(Xn,i), i = 1, ... , n - m + 1 . (7.45) 
The MBJ estimator of the variance of in is given by 
n-m+l 2 
VAR (') _ m 1 '" (-Cil ') MBJ "in - (n-m)' n-m+1 "in -"in (7.46) 
where == m -1 (nin - (n - m is the ith MEJ pseudo-value corre­
sponding to in. For consistency and finite sample properties of the MBJ 
and its other variants, we refer the reader to Kiinsch (1989), Liu and Singh 
(1992), Shao and Tu (1995), Davison and Hinkley (1997), and the references 
therein. Note that, if we set m == 1, i.e., if we delete a single observation at 
a time, then the MBJ variance estimator in (7.46) reduces to the classical 
delete-1 jackknife variance estimator for independent data 
1 n 2 
VAR (' ) - '" (-Cil ') J"in -n(n-1)L.... "in -"in 
"=1 
(7.4 7) 
For properties of the jackknife method for independent data, see Miller 
(1974), Efron (1982), Wu (1990), Liu and Singh (1992), Efron and Tib­
shirani (1993), Shao and Th (1995), Davison and Hinkley (1997), and the 
references therein. 
Next we describe the JAB method for dependent data. Let rpn == rpn(R.) be 
the MBB estimator of a level-2 parameter i.pn based on (overlapping) blocks 
of size R. from Xn = {Xl, ... , X n }. Let Hi = {Xi, ... , XiH-l}, i = 1, ... , N 
(with N = n-R.+ 1) denote the collection of all overlapping blocks contained 
in Xn that are used for defining the MBB estimator rpn. Also, let m be 
an integer such that (7.44) holds. Note that the MBB estimator rpn(R.) 
is defined in terms of the "basic building blocks" Hi'S. Hence, instead of 
deleting blocks of original observations {Xi, ... , Xi+m-l}, as done in the 
MBJ method described above, the JAB method of Lahiri (2002a) defines 
190 7. Eanpirical Choice if Lb: Block Si 
(1992). Here we describe Le overlapping version of We block jackie or he waving blocks jackknife (MBJ) of Kiinech (1989) and Lin and Singh 
(1992). {1ike the term “MBI3" the torm MB. was also utrodned by Lin aml Singh (19927). Lol m = 1, be a sequences of integers such hat 7 goes 
ta infinicy but al a xale dover ann, Le 
E a) wm hn tm ofl) as mene 
Here mn denotes the number of abservations {or ube size of the block) to be deleted for defining the MBJ poi values. For i = 1,...,n—m | |, let Kay = XX Xicmo1} denote the sox of observations afer the lock 
{Xie Kips—1} of size am has been deloted rom Ay. Thea, the ith MBJ 
point value 357 is defined as 
mt wld) i=l mt (7.45) 
The MI estimator of the variance of 4, is given by 
mnt 
= PE > wy) mas 
is the ith MPT pseudo value cor 
sponding Lo 4. For consistency and finite sample properties of Ube MBI sand iss or her variants, we refer the reader to Kiimsch (10803, Lin and Singh 
(1992), Slo ancl "Ln (1993), Davison and Uiuikley {1997}, and the references 
Usercin, Nole thal, if we sel sie = 1, Le, if we delele i single observation al a time, then the MIL) variance estimator in (7.46) reduces ta the classical 
delete: 1 jacklnifi wriancs estimator for independent data 
Lo 1 - at o y VRE sti mon 0) [&0] 
For properties of ube fackknife method for independent dara, see Miller (19741, Fron (1982), Wa {1990}, Liu snd Singh (1992), Elron and 13b- 
ebiraait {1993 Shao aud Ti (1995), Davison and Minkley (1997), and the references tere, 
Next we describe the JAB methad for dependent dati Let 2, = 2,(£} be the MBB estimaror of a level 2 parimetor yy based ou {overlapping blocks 
of size £ from X, = {X50 Xo} Let B — {X;. Xie abil N 
(ith & = n ~£+1) denote the callectian of all overlapping blocks conlained 
in A, that an: wsed for defluing the MB estimalor ¢n. Also, lot m he 
an integer ancl that (7.44) holds, Note thar the MBB ostimator (0) is defined in terns of the “basic building: Docks" 5s. Tene, instead of 
deleting blocks of original observatians {Xy.... Xi m1]. a5 done in the 
MBJ method described above, the JAI method of Lebiri (20024) defines 
where =! (= {1 — el 
=== p.200 ===
7.4 A Nonparametric Plug-in Method 191 
the jackknife point-values by deleting blocks of 13i's. Later in this section, 
we will discuss how this simple modification plays an important role in 
ensuring computational efficacy of the JAB method. 
Since there are N observed blocks of length g, we can define M == N -
m + 1 many JAB point-values corresponding to the bootstrap estimator 
CPn, by deleting the overlapping "blocks of blocks" {13i, ... , 13i+m-l} of size 
m for i = l, ... ,M. Let If = {l, ... ,N}\{i, ... ,i+m-1}, i = l, ... ,M. 
To define the ith JAB point-value == (g), we need to resample b = 
Ln/gJ blocks randomly and with replacement from the reduced collection 
{13j : j E If} and construct the MBB estimator of V'n using these resampled 
blocks. More precisely, suppose that Tn = tn{A.'n; B) be a random variable 
with probability distribution G n and let V'n = V'(Gn) for some functional V'. 
Let J i1, ... , Jib be a collection of b random variables such that, conditional 
on X n , these are iid with common distribution 
(7.48) 
Then, the resampled blocks to be used for defining the JAB point-value 
are given by 
{13*(i) - 13 .' - b} j = J;j' J - 1, ... , . (7.49) 
Let X;:(i) denote the resampled data obtained by concatenating {13;(i) , j = 
1, ... , b}. Also, let T;:(i) == tnl (X;: (i) ; On,i) be the MBB version of Tn, defined 
using the resampled data X;:(i) and using a suitable estimator On,i of B. 
Then, the JAB point-value is given by applying the functional V' to 
the conditional distribution an,i (say) of T;:(i) as 
(7.50) 
For an example illustrating the definition of T;:(i), suppose that 
(7.51) 
with On = H(Xn) and B = H(J.L) for some (smooth) function H : JRd -+ 
JR, where {XihEZ is a stationary sequence of JRd-valued random vectors, 
Xn = n-1 Xi and J.L = EX 1 . Let denote the MBB sample mean 
based on the nl = b.g resampled values in {13t) , j = 1, ... , b}. Then, the 
MBB version T;:(i) for the ith JAB point-value is defined as 
where = and where we set On,i H({ln,i) with {In,i = 
X-*(i) . 
E* n ,Z = 1, ... ,M. 
7.4 A Noopmemcetric Plugin Mefaod 161 
the jackknife point-values by deleting blocks of 5%. Later fa this section, 
wee will discs how this simphs modification plays an important rol in ensuring comprtational elicacy of the JAR mechad 
Since there are A ohsorved blodss of length £. we x a define 3 wn 1 1 many JAN poini-values corresponding to he hootatrap estimator 
¢ deleting the overlapping "blocks of Woks” {B.,..., Bis} ol size 
forts, 0 Let I? = {1, iim his ¥ 
To define the ith TAD polut-value we eed Lo resampled — 
L/¢: blocks randmmly and wizh replacement from the reduced collection 
{B, £5 € 19} and construct the MDT sstiustor of, wing these resampled 
blocs. More precisaly; supposs thot Ty = fa{ Xs: 6) be a random vauiable with profiaiility distribution (%., and ket 2, — (Ga) for some fnctionl 
Ls he, day he collection of b rudoms variables smelt that, cowditional on Xo, ese are iid wich common distribution 
Alda = fi = (¥ wm? gral ed, (7.48) 
Then, the resampled blocks tw bt used for defining the JAB point-vahue 
Ten A denote the resampled data abtained by earcatenaring {B 
Looby Also, ler 2050 = 0 (676, be the MBB veasion of Ty. delined 
wing the resampled data X70 
Then, che JAB point-value @ 
the couditional distribution G,., isay) of T 
Ba, 
and wing» sultable estinato fy, of 
is piven by app riya the fimersonai ¢ ro 
= iC 0 
“a For ann cximple illustrating Lhe defluition of 74°, suppose bal 
with fn, — H{X,) and # = H(p) lor sume (emoots) function H : B+ 
, where {X;}iex is a stasionary sequence of #valned random voctors, 
Xp=n tT Xi end p= EX1. Lot Xo denote the MBB sample moan 
Dased on the ry = bf zesampled values In {8,5 = 5}. Ther, the 
MBI version 75 for the ith JAIL point-value is defied ns 
—h) x. 
where 259 — HEE aud where we seb fl, — (jh) with fin, = 
EX M 
—0 731) 
0 Nats 
