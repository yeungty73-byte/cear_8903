from pathlib import Path
import ast,hashlib,json
import numpy as np
import pandas as pd

MARKER='# HM74A retained-support flag audit'
OLD=""" for name,target in [('calm','calm_b'),('smoke','smoke_b')]:
  flag=H[name].astype(str).str.strip().str.lower().map({'true':1,'false':0,'1':1,'0':0,'1.0':1,'0.0':0})
  if flag.isna().any() or not np.array_equal(flag.to_numpy(),H[target].astype(int).to_numpy()):raise ValueError('Legacy flag semantics differ:'+name)
"""
KEEP=" keep=H[f'pm25_{site}'].notna()&regional.notna()&H.drct.notna()&H.ws_ms.notna();d=H.loc[keep].copy()\n"
META='missingness_conditioned_not_modelled=True)'
PUBLISH="files=['hm74_calibration.py','hm74_core.py',"

def audit_legacy_flags(H,keep,base=None):
 base=Path('met/hm74_calibration') if base is None else Path(base);base.mkdir(parents=True,exist_ok=True)
 if isinstance(keep,pd.Series) and not keep.index.equals(H.index):raise ValueError('Flag audit mask index mismatch')
 included=np.asarray(keep,dtype=bool)
 if included.shape!=(len(H),):raise ValueError('Flag audit mask length mismatch')
 issues=[];counts=[];summaries=[]
 for name,target in [('calm','calm_b'),('smoke','smoke_b')]:
  if name not in H or target not in H:raise ValueError('Missing flag column:'+name)
  raw=H[name];normalised=raw.astype(str).str.strip().str.lower();decoded=normalised.map({'true':1,'false':0,'1':1,'0':0,'1.0':1,'0.0':0})
  legacy=H[target].astype(int);reconstructed=raw.astype(str).str.lower().isin(['true','1']).astype(int)
  if not np.array_equal(legacy.to_numpy(),reconstructed.to_numpy()):raise ValueError('Loaded legacy flag differs from pinned parser:'+name)
  unknown=decoded.isna().to_numpy();mismatch=(~unknown)&(decoded.to_numpy()!=legacy.to_numpy());bad=unknown|mismatch
  category=np.where(raw.isna().to_numpy(),'missing',np.where(unknown,'unrecognized',np.where(mismatch,'recognized_parser_disagreement','match')))
  q=pd.DataFrame(dict(flag=name,row_position=np.arange(len(H)),hour_utc=H['hour_utc'].astype(str).to_numpy() if 'hour_utc' in H else H['t'].astype(str).to_numpy(),raw_repr=raw.map(repr).to_numpy(),raw_type=raw.map(lambda x:type(x).__name__).to_numpy(),normalised=normalised.to_numpy(),candidate_decoded=decoded.to_numpy(),legacy_value=legacy.to_numpy(),in_fitted_support=included,category=category))
  issues.extend(q.loc[bad].to_dict('records'))
  c=q.groupby(['flag','raw_repr','raw_type','category','in_fitted_support'],dropna=False).size().reset_index(name='rows');counts.extend(c.to_dict('records'))
  summaries.append(dict(flag=name,dtype=str(raw.dtype),total_rows=len(H),retained_rows=int(included.sum()),retained_missing=int(((category=='missing')&included).sum()),retained_unrecognized=int(((category=='unrecognized')&included).sum()),retained_parser_disagreement=int((mismatch&included).sum()),retained_issues=int((bad&included).sum()),excluded_issues=int((bad&~included).sum())))
 columns=['flag','row_position','hour_utc','raw_repr','raw_type','normalised','candidate_decoded','legacy_value','in_fitted_support','category']
 I=pd.DataFrame(issues,columns=columns);C=pd.DataFrame(counts);I.to_csv(base/'flag_issues.csv',index=False);C.to_csv(base/'flag_value_counts.csv',index=False)
 blocked=sum(x['retained_issues'] for x in summaries)>0
 report=dict(status='FLAG_PREFLIGHT_BLOCKED' if blocked else 'RETAINED_FLAGS_MATCH_LEGACY',flags=summaries,raw_values_changed=False,legacy_values_changed=False,observation_mask_changed=False)
 (base/'flag_summary.json').write_text(json.dumps(report,indent=2),encoding='utf-8');print(json.dumps(report,indent=2),flush=True)
 if blocked:
  print('First retained-support issues:',I[I.in_fitted_support].head(12).to_json(orient='records'),flush=True)
  (base/'execution.json').write_text(json.dumps(dict(status='FLAG_PREFLIGHT_BLOCKED',flag_audit=report,simulations_started=False,applied=False,compiled=False,published=False),indent=2),encoding='utf-8')
  raise ValueError('Flag problems affect retained design rows;see flag_summary.json and flag_issues.csv. No flags were recoded.')
 return report

def revised_source(s):
 if MARKER in s:
  required=['from hm74_flagfix import audit_legacy_flags','flag_report=audit_legacy_flags(H,keep)',"'hm74_flagfix.py'",'flag_audit=flag_report)']
  if not all(x in s for x in required) or OLD in s:raise ValueError('Partial or conflicting flag repair')
  return s
 for text in [OLD,KEEP,META,PUBLISH,'import hm74_core as C\n']:
  if s.count(text)!=1:raise ValueError('Unexpected source;refuse blind patch:'+text[:70])
 new=s.replace(OLD,'',1).replace('import hm74_core as C\n','import hm74_core as C\nfrom hm74_flagfix import audit_legacy_flags\n'+MARKER+'\n',1)
 new=new.replace(KEEP,KEEP+' flag_report=audit_legacy_flags(H,keep)\n',1).replace(META,'missingness_conditioned_not_modelled=True,flag_audit=flag_report)',1).replace(PUBLISH,"files=['hm74_calibration.py','hm74_core.py','hm74_flagfix.py',",1)
 ast.parse(new)
 return new

def main():
 if not Path('.git').is_dir():raise ValueError('Run from the canonical repository')
 p=Path('hm74_calibration.py');raw=p.read_bytes();s=raw.decode('utf-8').replace('\r\n','\n');new=revised_source(s)
 if new!=s:
  backup=Path('.git/hm74_flagfix_backup');backup.mkdir(exist_ok=True);digest=hashlib.sha256(raw).hexdigest();b=backup/(digest+'.py')
  if not b.exists():b.write_bytes(raw)
  p.write_bytes(new.encode())
 base=Path('met/hm74_calibration');base.mkdir(parents=True,exist_ok=True)
 receipt=dict(status='PATCH_INSTALLED' if new!=s else 'PATCH_ALREADY_INSTALLED',source_sha256=hashlib.sha256(new.encode()).hexdigest(),legacy_model_changed=False,raw_data_changed=False,manuscript_changed=False,actual_flag_cause_known=False)
 (base/'flagfix_install.json').write_text(json.dumps(receipt,indent=2),encoding='utf-8')
 print(json.dumps(receipt,indent=2))
if __name__=='__main__':main()
