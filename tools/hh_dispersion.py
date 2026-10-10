# tools/hh_dispersion.py v0.2 (2026-10-09: unstable sigma_z exponent corrected from -1 to +1; everything else unchanged)
# tools/hh_dispersion.py v0.1 -- line-source dispersion kernel for the CEAR traffic layer (CS 8903, 2026-10-08).
# phi_{s,r}(m_t) = concentration at receptor s per unit emission rate on segment r under hourly met m_t [s m^-2];
# multiply by q_r,t [g s^-1 m^-1] (from TADA truck counts x emission factor) to get g m^-3.
# Formulation follows RLINE (Snyder, Venkatram, Heist, Perry, Petersen, Isakov 2013, Atmos. Environ. 77:748-756):
#   - line = numerical sum of ground-level Gaussian point sources (RLINE uses Romberg; here composite trapezoid,
#     n chosen so spacing < receptor distance, cf. their Eq.23-24);
#   - sigma_z Eq.18-19 with a=0.57, b_s=3, b_u=1.5; sigma_y Eq.21-22 with c=1.6, d_s=2.5, d_u=1.0;
#   - effective wind U_e = sqrt(2 sigma_v^2 + U(zbar)^2); sigma_v^2 = 0.6 w*^2 + 1.9 u*^2 (their Eq.7-8);
#   - meander weight f = 2 sigma_v^2 / U_e^2 (Eq.12); meander term radial, Eq.17; mean plume height Eq.20.
# Surface-layer bridge from KSAV (v0.1 stand-in for AERMET): Pasquill-Gifford class -> 1/L by Golder (1972) as
# tabulated in Seinfeld & Pandis; u* from the log law with Businger-Dyer corrections; w* = u*(zi/(k|L|))^(1/3),
# zi=1000 m, unstable only; sigma_v floored at 0.2 m/s (AERMOD minimum). Replace this block when an AERMET
# surface file exists; nothing downstream changes.
# Venkatram & Horst (2006) analytical approximation is NOT used in v0.1: its error grows past 60 deg and near-parallel
# winds are common on the I-516 / SR 21 axes; the numerical sum is cheap enough once vectorised.
import numpy as np
from math import erf, sqrt, pi, log, exp, radians
KAPPA=0.4; SV_MIN=0.2
GOLDER={1:(-0.096,0.029),2:(-0.037,0.029),3:(-0.002,0.018),4:(0.0,0.0),5:(0.004,-0.018),6:(0.035,-0.036),7:(0.035,-0.036)}
def obukhov_L(pg,z0):
    a,b=GOLDER[int(pg)]; invL=a+b*np.log10(z0)
    return 1e6 if abs(invL)<1e-6 else 1.0/invL
def psi_m(zeta):
    zeta=np.asarray(zeta,dtype=float)
    out=np.where(zeta>=0,-5.0*zeta,0.0)
    neg=zeta<0
    if np.any(neg):
        x=(1-16*zeta[neg])**0.25
        out=out.astype(float); out[neg]=2*np.log((1+x)/2)+np.log((1+x*x)/2)-2*np.arctan(x)+pi/2
    return out
def ustar(U_ref,z_ref,z0,L):
    return KAPPA*U_ref/max(float(log(z_ref/z0)-psi_m(z_ref/L)+psi_m(z0/L)),0.5)
def wind_at(z,us,z0,L):
    z=np.maximum(z,z0*1.01)
    return np.maximum(us/KAPPA*(np.log(z/z0)-psi_m(z/L)+psi_m(z0/L)),0.05)
def sigma_v(us,wstar): return max(sqrt(0.6*wstar**2+1.9*us**2),SV_MIN)
def wstar_est(us,L,zi=1000.0): return 0.0 if L>0 else us*(zi/(KAPPA*abs(L)))**(1/3)
def spreads(x,us,L,z0,wstar,zs=1.0,iters=6):
    """Vectorised RLINE Eq.18-22; x array of along-wind distances (m)."""
    x=np.maximum(np.asarray(x,dtype=float),1.0); sv=sigma_v(us,wstar)
    Ue=np.full_like(x,max(float(wind_at(2.0,us,z0,L)),sqrt(2)*sv)); sz=np.full_like(x,0.1)
    for _ in range(iters):
        r=us/Ue
        sz=0.57*r*x*(1+3*r*x/L)**(-2/3) if L>0 else 0.57*r*x*(1+1.5*r*x/abs(L))   # v0.2: unstable exponent +1 (RLINE Eq.19; Snyder et al. 2013; AERMOD RLINE TSD Eq.3), v0.1 had -1
        sz=np.maximum(sz,0.01)
        zbar=sqrt(2/pi)*sz*np.exp(-0.5*(zs/sz)**2)+zs*np.array([erf(v) for v in zs/(sqrt(2)*sz)])
        Ue=np.sqrt(2*sv**2+wind_at(zbar,us,z0,L)**2)
    sy=1.6*sv/us*sz*(1+2.5*sz/L) if L>0 else 1.6*sv/us*sz*(1+1.0*sz/abs(L))**(-0.5)
    return sz,np.maximum(sy,0.01),Ue
def line_conc(seg,rec,wdir_deg,us,L,z0,wstar,zs=1.0,n=None):
    """seg=((X1,Y1),(X2,Y2)) m in any local metric frame; rec=(Xr,Yr,Zr); wdir_deg = direction wind blows FROM.
    Returns s m^-2 (concentration per unit line-source strength)."""
    (X1,Y1),(X2,Y2)=seg; Xr,Yr,Zr=rec; Ls=sqrt((X2-X1)**2+(Y2-Y1)**2)
    if n is None:   # spacing must resolve both the receptor distance and the lateral plume width (cf. RLINE Eq.23-24)
        d=max(abs((X2-X1)*(Y1-Yr)-(X1-Xr)*(Y2-Y1))/Ls,1.0)
        _,sy_d,_=spreads(np.array([d]),us,L,z0,wstar,zs); h=min(d,float(sy_d[0]))/3.0
        n=int(min(max(Ls/h,33),8193))|1
    ang=radians(270-wdir_deg); cx,cy=np.cos(ang),np.sin(ang)
    t=np.linspace(0,1,n); Xs=X1+t*(X2-X1); Ys=Y1+t*(Y2-Y1)
    dx,dy=Xr-Xs,Yr-Ys; xr=dx*cx+dy*cy; yr=-dx*cy+dy*cx; R=np.maximum(np.hypot(dx,dy),1.0)
    sv=sigma_v(us,wstar)
    sz,sy,Ue=spreads(np.where(xr>0,xr,1.0),us,L,z0,wstar,zs)
    f=np.minimum(2*sv**2/Ue**2,1.0)
    vert=(np.exp(-0.5*((Zr-zs)/sz)**2)+np.exp(-0.5*((Zr+zs)/sz)**2))/(sqrt(2*pi)*sz)
    pl=np.where(xr>0,vert*np.exp(-0.5*(yr/sy)**2)/(sqrt(2*pi)*sy),0.0)
    szm,_,Uem=spreads(R,us,L,z0,wstar,zs)
    vertm=(np.exp(-0.5*((Zr-zs)/szm)**2)+np.exp(-0.5*((Zr+zs)/szm)**2))/(sqrt(2*pi)*szm)
    me=vertm/(2*pi*R)
    integrand=(1-f)*pl/Ue+f*me/Uem
    w=np.ones(n); w[0]=w[-1]=0.5
    return float(np.sum(w*integrand)*Ls/(n-1))
def met_bridge(ws_ms,pg_class,z0,z_ref=10.0):
    L=obukhov_L(pg_class,z0); us=ustar(max(ws_ms,0.3),z_ref,z0,L); return us,L,wstar_est(us,L)
def phi(seg,rec,ws_ms,drct,pg_class,z0,zs=1.0):
    us,L,ws=met_bridge(ws_ms,pg_class,z0); return line_conc(seg,rec,drct,us,L,z0,ws,zs)
if __name__=='__main__':
    z0=0.05; seg=((0.0,-5000.0),(0.0,5000.0))   # 10 km line: infinite-line check (Calder)
    for pg in (2,4,6):
        us,L,ws=met_bridge(3.0,pg,z0)
        for x in (50,200,500):
            c=line_conc(seg,(x,0.0,0.0),270,us,L,z0,ws,zs=0.0)
            sz,sy,Ue=spreads(np.array([x]),us,L,z0,ws,zs=0.0); sv=sigma_v(us,ws); f=2*sv**2/Ue[0]**2
            calder=sqrt(2/pi)/(Ue[0]*sz[0])
            print(f"pg{pg} x{x:>4}  numeric {c:.3e}  Calder (plume only) {calder:.3e}  f={f:.2f}  ratio numeric/((1-f)Calder+f*meander)~ {c/((1-f)*calder):.2f}")
    us,L,ws=met_bridge(3.0,4,z0)
    c1=line_conc(((0,0),(0,1000)),(100,500,1.5),270,us,L,z0,ws,n=129); c2=line_conc(((0,0),(0,1000)),(100,500,1.5),270,us,L,z0,ws,n=1025)
    print("convergence n=129 vs 1025:",round(c1/c2,4))
    us,L,ws=met_bridge(0.3,4,z0)
    cu=line_conc(((0,0),(0,1000)),(-100,500,1.5),270,us,L,z0,ws); cd=line_conc(((0,0),(0,1000)),(100,500,1.5),270,us,L,z0,ws)
    print("calm (0.3 m/s) upwind/downwind ratio:",round(cu/cd,2))
    us,L,ws=met_bridge(3.0,4,z0)
    print("oblique 85 deg vs normal, 1 km line, x=100:",round(line_conc(((0,0),(0,1000)),(100,500,1.5),185,us,L,z0,ws)/line_conc(((0,0),(0,1000)),(100,500,1.5),270,us,L,z0,ws),3))
