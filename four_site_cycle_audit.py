import itertools,json
from pathlib import Path
import numpy as np,pandas as pd
M={
'PM25':np.array([[0,.10362948173820274,.2906727994828008,.1304894900549597],[.10362948173820274,0,.20321850219791104,.0721470615825981],[.2906727994828008,.20321850219791104,0,.25049511542778913],[.1304894900549597,.0721470615825981,.25049511542778913,0]]),
'NO2':np.array([[0,.2957777208734669,.5870539893868676,.09836637900702916],[.2957777208734669,0,.5545984987750677,.3022421449019993],[.5870539893868676,.5545984987750677,0,.6195352725548019],[.09836637900702916,.3022421449019993,.6195352725548019,0]])}
MATCH=[((0,1),(2,3)),((0,2),(1,3)),((0,3),(1,2))]
EDGES=list(itertools.combinations(range(4),2))
def margins(D):
 return [min(D[e] for e in diag)-max(D[e] for e in EDGES if e not in diag) for diag in MATCH]
def compute():
 rows=[];tests=[]
 square=np.sqrt(((np.array([[0,0],[1,0],[1,1],[0,1]])[:,None,:]-np.array([[0,0],[1,0],[1,1],[0,1]])[None,:,:])**2).sum(2))
 assert np.isclose(max(margins(square)),np.sqrt(2)-1)
 rng=np.random.default_rng(1010)
 for name,D in M.items():
  g=margins(D);assert max(g)<0
  radius=-max(g)/2
  for k,diag in enumerate(MATCH):
   cycle=[e for e in EDGES if e not in diag]
   rows.append({'variable':name,'diagonal_pair':str(diag),'cycle_max':max(D[e] for e in cycle),'diagonal_min':min(D[e] for e in diag),'signed_H1_margin':g[k],'supnorm_threshold_for_open_loop':max(0,-g[k]/2)})
  for _ in range(1000):
   P=D.copy()
   for i,j in EDGES:P[i,j]=P[j,i]=max(0,D[i,j]+rng.uniform(-.99*radius,.99*radius))
   assert max(margins(P))<0
  diag=MATCH[int(np.argmax(g))];P=D.copy();eps=radius+1e-6
  for i,j in EDGES:P[i,j]=P[j,i]=D[i,j]+eps if (i,j) in diag else max(0,D[i,j]-eps)
  assert max(margins(P))>0
  tests.append({'variable':name,'no_loop_supnorm_bound':radius,'bounded_perturbation_checks':1000,'witness_above_bound':True,'scope':'unrestricted symmetric nonnegative dissimilarities; not posterior, metric-constrained, or population inference'})
 return pd.DataFrame(rows),tests
if __name__=='__main__':
 table,tests=compute();table.to_csv('four_site_cycle_sensitivity.csv',index=False);Path('four_site_cycle_checks.json').write_text(json.dumps(tests,indent=2));print(table.to_string(index=False))
