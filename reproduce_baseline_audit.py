from pathlib import Path
import pandas as pd,numpy as np,json,hashlib
paths=sorted(Path('.').glob('baseline_*.csv'))
if len(paths)!=10:raise SystemExit('Expected ten reviewed baseline summary CSVs in working directory.')
df=pd.concat([pd.read_csv(p) for p in paths],ignore_index=True)
keys=['station','window','site','lag_h','phi']
a=df[df.method.eq('row')];b=df[df.method.eq('clock')]
j=a.merge(b,on=keys,suffixes=('_row','_clock'),validate='one_to_one')
assert len(j)==len(a)==len(b)
assert j.support_sha256_row.eq(j.support_sha256_clock).all() and j.n_row.eq(j.n_clock).all()
assert np.allclose(j.dose_scale_row,j.dose_scale_clock)
j['delta_mean']=j.beta_mean_clock-j.beta_mean_row
j['sign_flip']=j.beta_mean_clock*j.beta_mean_row<0
for m in ['row','clock']:j['direction_'+m]=np.select([j['Pr_positive_'+m]>=.95,j['Pr_positive_'+m]<=.05],[1,-1],default=0)
j['direction_changed']=j.direction_row!=j.direction_clock
summary=j.groupby('window').agg(pairs=('delta_mean','size'),n_min=('n_row','min'),n_max=('n_row','max'),delta_min=('delta_mean','min'),delta_max=('delta_mean','max'),sign_flips=('sign_flip','sum'),threshold_changes=('direction_changed','sum'))
j.to_csv('baseline_paired_audit.csv',index=False);summary.to_csv('baseline_window_audit.csv');df[df.status.eq('TOO_THIN')].to_csv('baseline_unavailable_cells.csv',index=False)
Path('baseline_input_sha256.json').write_text(json.dumps({p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in paths},indent=2))
print(summary.to_string());print('CONDITIONAL SUMMARY AUDIT ONLY; no new empirical fit or source grade.')
