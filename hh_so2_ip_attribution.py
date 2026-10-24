r"""hh_so2_ip_attribution.py v0.1.1 -- 2026-10-12 CEAR. Exact beta-binomial change-point posterior for 1002 SO2 >=10 ppb hours,
then joins the NNE NEI source table. v0.1 expected sharege10; current hh_so2_offset.py writes share_ge_10. v0.1.1 accepts both spellings,
and checks n_h/nh and ym/month rather than using attribute access.
Inputs: met/so2_offset_monthly_v1.csv, met/nei_so2_sources_v1.csv, optionally met/so2_method_audit_v1.csv.
Outputs: met/so2_change_point_v1.csv, met/so2_ip_source_case_v1.csv.  Usage: python hh_so2_ip_attribution.py
"""
import os, numpy as np, pandas as pd
from scipy.special import betaln
A=B=0.5; IP="INTERNATIONAL PAPER - SAVANNAH"; CLOSURE="2025-10"
def pick(d,*xs):
    for x in xs:
        if x in d.columns: return x
    raise KeyError(f"need one of {xs}; got {list(d.columns)}")
def seg(k,n): return betaln(A+k.sum(),B+(n-k).sum())-betaln(A,B)
def main():
    m=pd.read_csv("met/so2_offset_monthly_v1.csv").copy()
    ym,n,share=pick(m,"ym","month"),pick(m,"n_h","nh"),pick(m,"share_ge_10","sharege10")
    m=m[pd.to_numeric(m[n],errors="coerce")>100].copy(); m["_n"]=pd.to_numeric(m[n],errors="coerce").astype(int); m["_k"]=np.rint(m["_n"]*pd.to_numeric(m[share],errors="coerce").fillna(0)).astype(int)
    ll=np.array([seg(m._k.iloc[:c],m._n.iloc[:c])+seg(m._k.iloc[c:],m._n.iloc[c:]) for c in range(1,len(m))]); p=np.exp(ll-ll.max()); p/=p.sum()
    cp=pd.DataFrame({"first_month_new_regime":m[ym].astype(str).iloc[1:].values,"log_marginal_relative":ll-ll.max(),"posterior":p}); cp["is_ip_closure_month"]=cp.first_month_new_regime.eq(CLOSURE); cp.to_csv("met/so2_change_point_v1.csv",index=False)
    c=int(p.argmax())+1; bef,aft=m.iloc[:c],m.iloc[c:]; l0=seg(m._k,m._n); l1=ll.max()+np.log(np.exp(ll-ll.max()).mean())
    s=pd.read_csv("met/nei_so2_sources_v1.csv"); wedge=s[(s.in_nne_1002.astype(str).str.lower().isin(["true","1"]))&(s.km_1002<=15)].copy(); wedge["is_ip_savannah"]=wedge.facility.str.upper().eq(IP); wedge["ip_8k_filed"]=np.where(wedge.is_ip_savannah,"2025-08-20",""); wedge["operations_expected_cease"]=np.where(wedge.is_ip_savannah,"2025-09-30",""); wedge.to_csv("met/so2_ip_source_case_v1.csv",index=False)
    print("== exact beta-binomial change-point posterior"); print(cp.sort_values("posterior",ascending=False).head(8).to_string(index=False,formatters={"posterior":"{:.8f}".format,"log_marginal_relative":"{:.3f}".format}))
    print("log10 Bayes factor: one change versus no change = %.2f"%((l1-l0)/np.log(10)))
    print("before/after modal change:",m[ym].iloc[c],"rate",round((bef._k.sum()+A)/(bef._n.sum()+A+B),6),"/",round((aft._k.sum()+A)/(aft._n.sum()+A+B),6),"hours",int(bef._k.sum()),"/",int(aft._k.sum()))
    print("== NNE NEI sources, 5--45 deg and <=15 km"); print(wedge.sort_values(["az_1002","tons_so2"],ascending=[True,False])[["facility","year","tons_so2","km_1002","az_1002","is_ip_savannah"]].to_string(index=False))
    audit=pd.read_csv("met/so2_method_audit_v1.csv") if os.path.exists("met/so2_method_audit_v1.csv") else pd.DataFrame(); changed=audit[(audit.ym==CLOSURE)&audit.changed_fields.fillna("").ne("")] if len(audit) else pd.DataFrame()
    print("== triangulation"); print("change posterior at 2025-10:",float(cp.loc[cp.first_month_new_regime.eq(CLOSURE),"posterior"].iloc[0])); print("IP in NNE wedge:",bool(wedge.is_ip_savannah.any()),"| analyser field change at 2025-10:","YES" if len(changed) else "no")
    print("Interpretation: NEI identifies the spatially dominant candidate and the 8-K supplies the closure date; it does not measure the mill's final 2025 stack rate.")
if __name__=="__main__": main()
