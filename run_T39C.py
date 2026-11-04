from pathlib import Path
import argparse, hashlib, importlib.util, json, subprocess, sys, shutil
import numpy as np
import pandas as pd

def load_module(path, name):
    spec=importlib.util.spec_from_file_location(name,path)
    mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod);return mod

def mst(D):
    parent=list(range(len(D)));result=[]
    def find(i):
        while parent[i]!=i:i=parent[i]
        return i
    for w,i,j in sorted((float(D[i,j]),i,j) for i in range(len(D)) for j in range(i+1,len(D))):
        a,b=find(i),find(j)
        if a!=b:parent[a]=b;result.append(w)
    return result

def examine(D,labels):
    D=np.asarray(D,float)
    if not np.isfinite(D).all() or (D<0).any() or not np.allclose(D,D.T) or not np.allclose(np.diag(D),0):raise ValueError('Invalid dissimilarity matrix')
    r=labels.index('tybee');ids=[i for i in range(len(labels)) if i!=r]
    mainland=max(mst(D[np.ix_(ids,ids)]));reference=float(D[r,ids].min())
    correlation=1-D
    eigen=np.linalg.eigvalsh(correlation)
    return dict(mainland=mainland,reference_attachment=reference,reference_isolated_until_mainland_connected=bool(reference>mainland+1e-12),pool_below_030=bool(mainland<.30),minimum_correlation_eigenvalue=float(eigen.min()),finite_matrix_psd=bool(eigen.min()>=-1e-10))

def exact_l1(A,B):
    a=np.array(mst(A));b=np.array(mst(B));x=np.unique(np.r_[0,1,a[(a>0)&(a<1)],b[(b>0)&(b<1)]])
    m=(x[:-1]+x[1:])/2
    return float(np.dot(np.diff(x),np.abs((a[:,None]>m).sum(0)-(b[:,None]>m).sum(0))))

def put(path,text):
    path.parent.mkdir(parents=True,exist_ok=True)
    if path.exists() and path.read_text(encoding='utf-8')!=text:raise RuntimeError('Refusing to overwrite '+str(path))
    path.write_text(text,encoding='utf-8')

def run(root,compile_pdf=False):
    root=Path(root).resolve();dest=root/'met/T39C';dest.mkdir(parents=True,exist_ok=True)
    source=root/'text_lit/repo/literature/gneiting2002_excerpt.txt'
    inventory=root/'inventory/inventory_3roots.csv'
    if not inventory.exists():inventory=root/'inventory_3roots.csv'
    if not inventory.exists():raise RuntimeError('Inventory absent; stopped')
    pd.read_csv(inventory,low_memory=False)
    reading=source.read_text(encoding='utf-8')
    original=(root/'hh_reading_graph.py').read_text(encoding='utf-8')
    anchor='        keep = g[0]; S2[keep] = set().union(*(S[t] for t in g)); kind[keep] = V[keep]' + chr(10) + '        if len(g) == 2: merged[keep] = g[1]'
    if original.count(anchor)!=1:raise RuntimeError('Graph version changed; review before patching')
    replacement='        if len(g) == 2 and any(V[t] in ("seed", "given") for t in g):'+chr(10)+'            for t in g:'+chr(10)+'                S2[t] = S[t]; kind[t] = V[t]'+chr(10)+'            continue'+chr(10)+anchor
    graph=dest/'hh_reading_graph_seedguard.py';put(graph,original.replace(anchor,replacement))
    seeds='covariance;stationarity;space-time interaction'
    logs=[]
    for cmd in [[sys.executable,str(graph),str(source),'--root',str(dest),'--tag','T39C','--seed',seeds,'--maxdf','1','--top-edges','10000'],[sys.executable,str(root/'hh_reading_radius.py'),str(source),'--root',str(dest),'--tag','T39C','--seed',seeds,'--cover','1']]:
        p=subprocess.run(cmd,capture_output=True,text=True);logs.append(dict(command=cmd,stdout=p.stdout,stderr=p.stderr,returncode=p.returncode))
        if p.returncode:raise RuntimeError(p.stdout+p.stderr)
    put(dest/'reading_execution.json',json.dumps(logs,indent=2))
    rows=[];hashes={}
    for variable in ['pm25','no2']:
        mats={}
        for kind in ['response','availability']:
            path=root/f'met/HN_tensor_topology_v1/dist_{kind}_{variable}.csv'
            f=pd.read_csv(path,index_col=0)
            if list(f.index)!=list(f.columns):raise ValueError('Matrix label order differs')
            mats[kind]=f;hashes[str(path.relative_to(root))]=hashlib.sha256(path.read_bytes()).hexdigest()
        if list(mats['response'].index)!=list(mats['availability'].index):raise ValueError('Support matrix labels differ')
        r=examine(mats['response'].values,list(mats['response'].index))
        rows.append(dict(variable=variable,**r,exact_l1_0_1=exact_l1(mats['availability'].values,mats['response'].values)))
    result=pd.DataFrame(rows);put(dest/'matrix_audit.csv',result.to_csv(index=False))
    source_hash=hashlib.sha256(source.read_bytes()).hexdigest()
    reading_note='# T39C source examination\nPrivate research history.\nGneiting (2002), Nonseparable, stationary covariance functions for space-time data; repository excerpt, PDF page labels 2,3,5,7,8. Source text examined, not a fresh PDF extraction.\nSeedguard graph and radius executed; source SHA256 '+source_hash+'.\nThe excerpt distinguishes covariance validity from the empirical plausibility of stationarity and full symmetry, and discusses seasonal adjustment before modeling wind residuals.\nAction: examine 1-D_R for positive semidefiniteness before treating correlation-derived topology as a covariance input. A finite-matrix check does not establish a valid covariance function at unobserved locations or justify annual pooling. Full source formula verification remains outstanding.\n'
    method_note='# T39C matrix audit\nPrivate research history.\nStored PM2.5 and NO2 response matrices audited on identical site labels. Output: met/T39C/matrix_audit.csv. New checks: eigenvalues of 1-D_R; strict reference isolation; induced-mainland MST; exact step-function Betti L1 on [0,1].\nAssumptions: finite symmetric dissimilarities and admissible upstream pair estimates. Matrix PSD is necessary, not a proof of stationarity, source attribution, or covariance validity beyond these four sites. Numeric unsupported-pair sentinels cannot be diagnosed from matrices alone.\nNo posterior or raw-panel rerun; no Bayesian grade assigned. Original methods remain unchanged. Candidate TeX generated from this run, not integrated into the canonical manuscript.\n'
    put(root/'literature/READING_NOTES_v1_add_T39C.md',reading_note)
    put(root/'literature/METHOD_NOTES_v1_add_T39C.md',method_note)
    values='; '.join(r['variable']+': '+format(r['minimum_correlation_eigenvalue'],'.6f') for r in rows)
    panel=r'\begin{signpost}{Correlation geometry and covariance admissibility}'+'\n'+r'\textbf{Objects.} \(R=\mathbf1\mathbf1^{\mathsf T}-D_R\), \(\lambda_{\min}(R)\).\\'+'\n'+r'\textbf{Rule.} \(R\succeq0\) is a finite-matrix admissibility condition, not a stationarity test.\\'+'\n'+r'\textbf{Observed eigenvalues.} '+values+r'.\\'+'\n'+r'\textbf{Judgement.} These four-site checks do not establish covariance validity at unobserved locations, justify annual pooling, or identify freight emissions.'+'\n'+r'\end{signpost}'+'\n'
    put(root/'tex_staged/T39C_covariance_panel.tex',panel)
    status=dict(input_hashes=hashes,source_sha256=source_hash,posterior_run=False,canonical_tex_changed=False,compiled=False)
    if compile_pdf:
        hygiene=load_module(root/'hh_tex_hygiene.py','hygiene_T39C')
        standalone=r'\documentclass{article}\usepackage{amsmath,amssymb}\newenvironment{signpost}[1]{\section*{#1}}{}\begin{document}'+'\n'+panel+'\n'+r'\end{document}'
        clean,*_=hygiene.run(standalone)
        if hygiene.residual(clean):raise RuntimeError('Hygiene residuals; stopped')
        build=dest/'build';build.mkdir(exist_ok=True);put(build/'T39C.tex',clean)
        engine=shutil.which('xelatex')
        if not engine:raise RuntimeError('xelatex absent; TeX candidate retained, not compiled')
        for k in [1,2]:
            p=subprocess.run([engine,'-interaction=nonstopmode','-halt-on-error','T39C.tex'],cwd=build,capture_output=True,text=True)
            put(build/f'compile_{k}.txt',p.stdout+p.stderr)
            if p.returncode:raise RuntimeError('Compile failed; inspect build logs')
        put(build/'warning_context.md',hygiene.warn_context(clean,str(build/'T39C.log')))
        status['compiled']=True;status['visual_QA']=False
    put(dest/'execution.json',json.dumps(status,indent=2))
    files=[p for p in dest.rglob('*') if p.is_file() and '__pycache__' not in p.parts]+[root/'tex_staged/T39C_covariance_panel.tex',root/'literature/READING_NOTES_v1_add_T39C.md',root/'literature/METHOD_NOTES_v1_add_T39C.md']
    delta=pd.DataFrame([dict(path=str(p.relative_to(root)),bytes=p.stat().st_size,sha256=hashlib.sha256(p.read_bytes()).hexdigest()) for p in files])
    put(root/'inventory/inventory_delta_T39C.csv',delta.to_csv(index=False))
    print(result.to_string(index=False));print('T39C_MATRIX_AUDIT_COMPLETE; posterior_run=False; canonical_tex_changed=False')

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--root',default='.');p.add_argument('--compile',action='store_true');args=p.parse_args();run(args.root,args.compile)
