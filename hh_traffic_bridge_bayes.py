#!/usr/bin/env python
"""hh_traffic_bridge_bayes.py v0.1 (2026-10-09) -- hierarchical re-fit of the traffic-to-concentration bridge.
Model: eps_{s,t} ~ Student-t_nu(a_s + e X_{s,t} + beta_s port_{s,t}, sigma_s), one e shared by og/hh/wv,
prior e ~ LogNormal(log sqrt(0.03*0.8), 1.0) (95% [0.02, 1.08], spanning MOVES4 DPF-era 0.03 to pre-2007 0.8),
a_s, beta_s ~ N(0, 5^2), log sigma_s ~ N(log 3, 1.5^2), log(nu-2) ~ N(log 4, 1.5^2).
Posterior by random-walk Metropolis from the Laplace mode (4 chains x 20,000, burn 5,000; Rhat printed).
Second model: e by window (other/ctrl25/pre26/post26) -- reported beside OLS, capped OLS, decile-binned slope and
Spearman per window, because the t-likelihood window slopes are NOT robust (see robustness CSV): the X-y relation
is concave (y ~ log10 X; decile means of X span 3 orders of magnitude), so a window-specific linear e is not stably
identified. Do not read the window e as emission factors.
Geometry (reconstructed; hh_traffic_bridge.py v0.1 was never committed): I-516 segment 510129 (32.09466,-81.13489)
-> 510137 (32.06166,-81.13849), 3.66 km; Louisville Rd (32.0821,-81.1340)->(32.0818,-81.1160), 1.70 km; receptors from
hh_map.py SITES; z0 = 0.3 m, receptor 2 m, source 1 m; local tangent plane at (32.08,-81.13). Reproduction check against
met/hh_traffic_bridge_v1.csv printed at stage 'data': OLS all-hours og 0.464 (v1 0.456), hh 0.103 (0.112), wv 0.687 (0.669).
Stages (each well under a minute; caches in met/_bridge_cache/): phi -> data -> shared -> window.
  python hh_traffic_bridge_bayes.py phi|data|shared|window|all
Inputs: hh_hourly_v2.csv, tada_raw/drakewell/000000510129*.csv, 000000510649*.csv, tools/hh_dispersion.py.
Outputs (met/): hh_bridge_bayes_v1.csv, hh_bridge_bayes_window_edX_v1.csv, hh_bridge_window_slope_robustness_v1.csv,
hh_bridge_decile_v1.csv.  Seeds: shared 8903, window 8904.
"""
import sys, glob, math, os, pickle, importlib.util, numpy as np, pandas as pd
from scipy.special import gammaln, erf as serf
from scipy.optimize import minimize
from scipy.stats import spearmanr
SITES={"og":(32.058014,-81.12940),"hh":(32.090885,-81.12134),"wv":(32.088720,-81.14223)}
EXC={'og':'excess_ogeecheeton','hh':'excess_hudson','wv':'excess_woodville'}
PORT={'og':'fromport_ogeecheeton','hh':'fromport_hudson','wv':'fromport_woodville'}
Z0=0.3; LAT0,LON0=32.08,-81.13; CACHE='met/_bridge_cache'; WINS=['other','ctrl25','pre26','post26']
HOURLY=os.environ.get('HH_HOURLY','hh_hourly_v2.csv'); KERNEL=os.environ.get('HH_KERNEL','tools/hh_dispersion.py')
F516=os.environ.get('HH_F516') or (sorted(glob.glob('tada_raw/drakewell/000000510129*.csv')) or sorted(glob.glob('000000510129*.csv')))[0]
F649=os.environ.get('HH_F649') or (sorted(glob.glob('tada_raw/drakewell/000000510649*.csv')) or sorted(glob.glob('000000510649*.csv')))[0]
def xy(lat,lon): return ((lon-LON0)*111320*math.cos(math.radians(LAT0)),(lat-LAT0)*110574)
SEG={'i516':(xy(32.09466,-81.13489),xy(32.06166,-81.13849)),'louis':(xy(32.0821,-81.1340),xy(32.0818,-81.1160))}
REC={s:(*xy(*c),2.0) for s,c in SITES.items()}
def hourly_heavy(f):
    d=pd.read_csv(f); d=d[d.Statistic.str.match(r'\d{4}-\d{2}-\d{2}')].copy(); d['date']=pd.to_datetime(d.Statistic)
    hc=[f'{i:02d}:00' for i in range(24)]
    for c in hc+[f'F{i}' for i in range(8,14)]: d[c]=pd.to_numeric(d[c],errors='coerce')
    d['heavy']=d[[f'F{i}' for i in range(8,14)]].sum(1); g=d.groupby('date')[hc+['heavy']].sum()
    v=g[hc].values; sh=v/np.where(v.sum(1,keepdims=True)>0,v.sum(1,keepdims=True),np.nan)
    H=pd.DataFrame(sh*g.heavy.values[:,None],index=g.index,columns=range(24)).stack()
    H.index=[pd.Timestamp(dt)+pd.Timedelta(hours=int(hr)) for dt,hr in H.index]; return H
def load_h():
    h=pd.read_csv(HOURLY,parse_dates=['hour_utc']); h['ws_r']=h.ws_ms.round(1); h['dr_r']=((h.drct/10).round()*10)%360; return h
def stage_phi():
    os.makedirs(CACHE,exist_ok=True)
    sp=importlib.util.spec_from_file_location('hd',KERNEL); hd=importlib.util.module_from_spec(sp); sp.loader.exec_module(hd); hd.erf=lambda v: float(serf(v))
    h=load_h(); cells=h.dropna(subset=['ws_ms','drct','pg_class'])[['ws_r','dr_r','pg_class']].drop_duplicates().values
    PHI={(float(w),float(d),int(p)):{(sn,rn):hd.phi(sg,rc,max(float(w),0.3),float(d),int(p),Z0,zs=1.0) for sn,sg in SEG.items() for rn,rc in REC.items()} for w,d,p in cells}
    pickle.dump(PHI,open(f'{CACHE}/phi.pkl','wb')); print('phi cells',len(PHI))
def stage_data():
    PHI=pickle.load(open(f'{CACHE}/phi.pkl','rb')); h=load_h()
    hl=h.hour_utc.dt.tz_convert('America/New_York').dt.tz_localize(None); h['H_i516']=hl.map(hourly_heavy(F516)); h['H_louis']=hl.map(hourly_heavy(F649))
    keys=list(zip(h.ws_r,h.dr_r,h.pg_class))
    def look(k,sn,rn):
        if k[2]!=k[2]: return np.nan
        kk=(k[0],k[1],int(k[2])); return PHI[kk][(sn,rn)] if kk in PHI else np.nan
    for rn in REC:
        p1=np.array([look(k,'i516',rn) for k in keys]); p2=np.array([look(k,'louis',rn) for k in keys])
        h[f'X_{rn}']=1e6*(p1*h.H_i516.values+p2*h.H_louis.values)/3600/1000
    ok=(~h.smoke.astype(bool))&(~h.calm.fillna(True).astype(bool)); D=[]
    for s in SITES:
        m=ok&h[EXC[s]].notna()&h[f'X_{s}'].notna()
        D.append(pd.DataFrame({'site':s,'y':h.loc[m,EXC[s]].values,'X':h.loc[m,f'X_{s}'].values,'port':h.loc[m,PORT[s]].astype(float).values,'win':h.loc[m,'win'].values}))
    D=pd.concat(D,ignore_index=True); D.to_pickle(f'{CACHE}/D.pkl')
    for s in SITES:
        d_=D[D.site==s]; print('reproduction check',s,'OLS slope',round(np.polyfit(d_.X,d_.y,1)[0],3),'n',len(d_))
def tll(y,mu,sig,nu): z=(y-mu)/sig; return np.sum(gammaln((nu+1)/2)-gammaln(nu/2)-0.5*np.log(nu*np.pi)-np.log(sig)-(nu+1)/2*np.log1p(z*z/nu))
MU=np.log(np.sqrt(0.03*0.8)); SD=np.log(0.8/0.03)/3.3
def sample(lp,th0,chains,iters,burn,rng):
    res=minimize(lambda t:-lp(t),th0,method='L-BFGS-B'); n=len(th0); H=np.zeros((n,n)); eps=1e-4; I=np.eye(n)
    for i in range(n):
        for j in range(i,n):
            f=lambda di,dj: lp(res.x+I[i]*di+I[j]*dj)
            H[i,j]=H[j,i]=-(f(eps,eps)-f(eps,-eps)-f(-eps,eps)+f(-eps,-eps))/(4*eps*eps)
    C=np.linalg.inv(H); L=np.linalg.cholesky(C*(2.38**2/n)*0.6); out=[]
    for c in range(chains):
        th=res.x+np.linalg.cholesky(C)@rng.standard_normal(n); l=lp(th); o=np.empty((iters,n))
        for i in range(iters):
            pr=th+L@rng.standard_normal(n); lpp=lp(pr)
            if np.log(rng.random())<lpp-l: th,l=pr,lpp
            o[i]=th
        out.append(o[burn:])
    return out
def rhat(arrs):
    m=len(arrs); nn=len(arrs[0]); means=np.array([a.mean() for a in arrs]); v=np.array([a.var(ddof=1) for a in arrs]); B=nn*means.var(ddof=1); W=v.mean(); return float(np.sqrt(((nn-1)/nn*W+B/nn)/W))
q=lambda v:(round(float(np.median(v)),3),round(float(np.percentile(v,2.5)),3),round(float(np.percentile(v,97.5)),3))
def unpack(D):
    sites=list(SITES); idx=D.site.map({s:i for i,s in enumerate(sites)}).values; return sites,idx,D.y.values,D.X.values,D.port.values
def stage_shared():
    D=pd.read_pickle(f'{CACHE}/D.pkl'); sites,idx,y,X,P=unpack(D); rng=np.random.default_rng(8903)
    def lp(th):
        e=np.exp(th[0]); a=th[1:4]; b=th[4:7]; ls=th[7:10]; nu=2+np.exp(th[10])
        return tll(y,a[idx]+e*X+b[idx]*P,np.exp(ls)[idx],nu)-0.5*((th[0]-MU)/SD)**2-0.5*np.sum((a/5)**2)-0.5*np.sum((b/5)**2)-0.5*np.sum(((ls-np.log(3))/1.5)**2)-0.5*((th[10]-np.log(4))/1.5)**2
    ch=sample(lp,np.array([np.log(.3),0,0,0,0,0,0,np.log(3),np.log(3),np.log(3),np.log(4.)]),4,20000,5000,rng); S=np.vstack(ch); np.save(f'{CACHE}/S_shared.npy',S)
    print('Rhat log e',round(rhat([c[:,0] for c in ch]),3),'nu',round(rhat([c[:,10] for c in ch]),3))
    e=np.exp(S[:,0]); nu=2+np.exp(S[:,10])
    rows=[dict(param='e (shared, g PM2.5 per heavy-veh-km)',**dict(zip(['median','lo','hi'],q(e))),note=f'prior LogNormal(log sqrt(0.03*0.8), 1.0), prior 95% [0.022, 1.08]; P(e<0.1)={(e<0.1).mean():.3f}'),
          dict(param='nu (Student-t df)',**dict(zip(['median','lo','hi'],q(nu))),note='prior log(nu-2)~N(log 4,1.5)')]
    for i,s in enumerate(sites): rows.append(dict(param=f'beta_port_{s} (ug/m3)',**dict(zip(['median','lo','hi'],q(S[:,4+i]))),note='per-receptor terminal-sector indicator, constant across windows'))
    for i,s in enumerate(sites): rows.append(dict(param=f'sigma_{s} (ug/m3)',**dict(zip(['median','lo','hi'],q(np.exp(S[:,7+i])))),note='t scale'))
    pd.DataFrame(rows).to_csv('met/hh_bridge_bayes_v1.csv',index=False); print(pd.DataFrame(rows).to_string())
    ed=[]
    for s in sites:
        g=D[D.site==s].groupby('win').X.mean()
        for lab,d in [('post26-pre26',g.get('post26',np.nan)-g.get('pre26',np.nan)),('post26-ctrl25',g.get('post26',np.nan)-g.get('ctrl25',np.nan))]:
            v=e*d; ed.append(dict(site=s,contrast=lab,dXbar=round(d,4),edX_med=round(float(np.median(v)),4),edX_lo=round(float(np.percentile(v,2.5)),4),edX_hi=round(float(np.percentile(v,97.5)),4)))
    pd.DataFrame(ed).to_csv('met/hh_bridge_bayes_window_edX_v1.csv',index=False); print(pd.DataFrame(ed).to_string())
def stage_window():
    D=pd.read_pickle(f'{CACHE}/D.pkl'); sites,idx,y,X,P=unpack(D); rng=np.random.default_rng(8904); S=np.load(f'{CACHE}/S_shared.npy')
    wi=D.win.map({w:i for i,w in enumerate(WINS)}).values
    def lp(th):
        e=np.exp(th[0:4])[wi]; a=th[4:7]; b=th[7:10]; ls=th[10:13]; nu=2+np.exp(th[13])
        return tll(y,a[idx]+e*X+b[idx]*P,np.exp(ls)[idx],nu)-0.5*np.sum(((th[0:4]-MU)/SD)**2)-0.5*np.sum((a/5)**2)-0.5*np.sum((b/5)**2)-0.5*np.sum(((ls-np.log(3))/1.5)**2)-0.5*((th[13]-np.log(4))/1.5)**2
    ch=sample(lp,np.concatenate([[np.log(.4)]*4,S.mean(0)[1:]]),3,15000,4000,rng); ew=np.exp(np.vstack(ch)[:,0:4])
    print('Rhat window e',[round(rhat([c[:,k] for c in ch]),3) for k in range(4)]); rb=[]
    for s in sites:
        d_=D[D.site==s]
        for w in ['ctrl25','pre26','post26']:
            dd=d_[d_.win==w]
            if len(dd)==0: continue
            k=WINS.index(w); bm=dd.groupby(pd.qcut(dd.X,10,labels=False,duplicates='drop')).agg(X=('X','mean'),y=('y','mean')); cap=dd[dd.X<=dd.X.quantile(.95)]
            rb.append(dict(site=s,win=w,n=len(dd),e_t_shared_sites=q(ew[:,k])[0],e_t_lo=q(ew[:,k])[1],e_t_hi=q(ew[:,k])[2],ols=round(np.polyfit(dd.X,dd.y,1)[0],3),ols_X_le_p95=round(np.polyfit(cap.X,cap.y,1)[0],3),binned_decile=round(np.polyfit(bm.X,bm.y,1)[0],3),spearman=round(spearmanr(dd.X,dd.y).correlation,3)))
    pd.DataFrame(rb).to_csv('met/hh_bridge_window_slope_robustness_v1.csv',index=False); print(pd.DataFrame(rb).to_string())
    dec=[]
    for s in sites:
        d_=D[D.site==s]; bm=d_.groupby(pd.qcut(d_.X,10,labels=False,duplicates='drop')).agg(X=('X','mean'),y=('y','mean'),n=('y','size'))
        for k,r in bm.iterrows(): dec.append(dict(site=s,decile=int(k)+1,Xbar=round(r.X,4),ybar=round(r.y,3),n=int(r.n)))
    pd.DataFrame(dec).to_csv('met/hh_bridge_decile_v1.csv',index=False)
if __name__=='__main__':
    st=sys.argv[1] if len(sys.argv)>1 else 'all'
    for s_ in (['phi','data','shared','window'] if st=='all' else [st]): globals()['stage_'+s_]()
