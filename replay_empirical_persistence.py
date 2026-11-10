from pathlib import Path
import pandas as pd,itertools

def persistence(D):
 n=len(D);simp=[((i,),0.) for i in range(n)]
 simp += [(e,float(D[e[0],e[1]])) for e in itertools.combinations(range(n),2)]
 simp += [(tri,max(float(D[i,j]) for i,j in itertools.combinations(tri,2))) for tri in itertools.combinations(range(n),3)]
 simp.sort(key=lambda z:(z[1],len(z[0]),z[0]));ix={x[0]:i for i,x in enumerate(simp)};cols={};pivot={};bars=[]
 for j,(face,t) in enumerate(simp):
  col={ix[x] for x in itertools.combinations(face,len(face)-1)} if len(face)>1 else set()
  while col and max(col) in pivot:col ^= cols[pivot[max(col)]]
  cols[j]=col
  if col:
   k=max(col);pivot[k]=j
   if t>simp[k][1]:bars.append({'dimension':len(simp[k][0])-1,'birth':simp[k][1],'death':t,'simplex':face})
 return bars
if __name__=='__main__':
 rows=[]
 for var in ['PM25','NO2']:
  d=pd.read_csv('dist_response_'+var+'.csv',index_col=0)
  for b in persistence(d.to_numpy()):rows.append({'variable':var,**b})
 out=pd.DataFrame(rows);out.to_csv('empirical_persistence_replay.csv',index=False);print(out.to_string(index=False));print('Replay of stored empirical dissimilarities; no new joint posterior or bootstrap fit.')
