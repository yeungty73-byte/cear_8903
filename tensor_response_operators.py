import numpy as np,json
from pathlib import Path

def cp_cell_moments(means,covs):
    means=np.asarray(means,float);covs=np.asarray(covs,float)
    mu=np.prod(means,axis=0).sum()
    second=np.prod(covs+np.einsum('nr,ns->nrs',means,means),axis=0).sum()
    return float(mu),float(second-mu*mu)

def disparity_draws(C,weights,reference):
    C=np.asarray(C,float);w=np.asarray(weights,float)
    if C.ndim!=4 or w.shape!=(C.shape[2],) or not np.isclose(w.sum(),1) or np.any(w<0):raise ValueError('Expected draw x site x time x pollutant and normalized target weights')
    if not np.isfinite(C).all():raise ValueError('Missing posterior concentrations cannot silently become zero')
    return np.einsum('mstk,t->msk',C-C[:,reference:reference+1,:,:],w)

def conditional_ppc(observed,replicated,mask,statistic):
    y=np.asarray(observed);rep=np.asarray(replicated);mask=np.asarray(mask,bool)
    if rep.shape[1:]!=y.shape or mask.shape!=y.shape:raise ValueError('Observation support mismatch')
    target=statistic(y[mask]);values=np.array([statistic(r[mask]) for r in rep])
    return {'observed':float(target),'replicated':values,'tail_probability':float(np.mean(values>=target))}

def selftest():
    mu=np.ones((3,1));V=np.full((3,1,1),.2);mean,var=cp_cell_moments(mu,V)
    assert np.isclose(var,.728)
    legacy_prediction=.6;legacy_noise_update=.2
    rng=np.random.default_rng(492);a=rng.normal(1,np.sqrt(.2),(300000,3));mc=float(np.prod(a,axis=1).var())
    assert abs(mc-var)<.015
    C=rng.normal(size=(50,4,6,2));w=np.full(6,1/6);d=disparity_draws(C,w,3)
    assert np.allclose(d[:,3,:],0)
    assert np.allclose(d,np.sum((C-C[:,3:4,:,:])*w[None,None,:,None],axis=2))
    shifted=C+rng.normal(size=(50,1,6,2));assert np.allclose(disparity_draws(shifted,w,3),d)
    observed=np.array([1.,2.,999.]);rep=np.array([[1.,2.,-999.],[2.,3.,999.]])
    p=conditional_ppc(observed,rep,np.array([1,1,0],bool),np.mean);assert p['tail_probability']==1 and p['observed']==1.5
    result={'fixture':'independent rank-one Gaussian factors, not a CEAR empirical refit','exact_cp_variance':var,'legacy_first_order_latent_variance':legacy_prediction,'legacy_noise_update_variance_term':legacy_noise_update,'monte_carlo_variance':mc,'draws':300000,'seed':492,'aggregation_tests':'reference zero, common-mode cancellation, direct sum equality','ppc_test':'fixed observed mask; no null-model probability interpretation'}
    D=np.array([[0,.1,.2,.3],[.1,0,.3,.4],[.2,.3,0,.5],[.3,.4,.5,0]])
    parent=list(range(4))
    def find(i):
        while parent[i]!=i:i=parent[i]
        return i
    edges=[]
    for weight,i,j in sorted((D[i,j],i,j) for i in range(4) for j in range(i+1,4)):
        a,b=find(i),find(j)
        if a!=b:parent[a]=b;edges.append((float(weight),i,j))
    assert 0 in edges[-1][1:] and np.min(D[0,1:])<edges[-1][0]
    result['reference_merge_fixture']={'mst_edges':edges,'legacy_endpoint_test':True,'reference_first_merge':float(np.min(D[0,1:])),'global_connection':edges[-1][0],'nonreference_mst_edges_after_endpoint_filter':sum(0 not in e[1:] for e in edges),'interpretation':'last-edge endpoint does not establish reference singleton merging last; endpoint exclusion may yield empty pool set'}
    return result
if __name__=='__main__':
    result=selftest();Path('tensor_operator_checks.json').write_text(json.dumps(result,indent=2));print(json.dumps(result,indent=2))
