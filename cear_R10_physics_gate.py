"""Synthetic physics-transfer gates; not a CEAR fit or manuscript promotion."""
from pathlib import Path
import json
import numpy as np
import pandas as pd
from scipy.optimize import linprog

def run(out):
    out=Path(out);out.mkdir(parents=True,exist_ok=True)
    train=np.array([[0.,0.],[1.,1.]])
    rows=[]
    for x in [np.array([0.,1.]),np.array([.5,.5])]:
        hull=linprog(np.zeros(2),A_eq=np.vstack([train.T,np.ones(2)]),b_eq=np.r_[x,1],bounds=(0,None),method='highs').success
        rows.append(dict(x=float(x[0]),y=float(x[1]),inside_ranges=bool(((x>=0)&(x<=1)).all()),inside_hull=bool(hull)))
    assert not rows[0]['inside_hull'] and rows[1]['inside_hull']
    dimensions=np.array([[0,0,0,1],[1,1,2,-3],[-1,0,-1,0]])
    assert np.array_equal(dimensions@np.array([1,1,-1,0]),np.zeros(3))
    mean=2/1.25;variance=1-1/1.25
    assert not np.isclose(mean,2) and not np.isclose(variance,.25)
    pd.DataFrame(rows).to_csv(out/'support_counterexample.csv',index=False)
    result=dict(status='SYNTHETIC_GATES_PASSED',CEAR_fit=False,manuscript_promoted=False,noisy_GP_mean=mean,noisy_GP_latent_variance=variance,dimensionless_Pe_verified=True)
    (out/'execution.json').write_text(json.dumps(result,indent=2),encoding='utf-8')
    note="""# R10 physics-transfer gates

Read: Tartakovsky, Barajas-Solano and He, conditional Karhunen-Loeve expansions, DOI 10.1016/j.jcp.2020.109904; Oppenheimer, Doman and Merrick, Buckingham Pi, DOI 10.1016/j.jcp.2022.111810. Full extracted article text inspected natively; figures not visually verified. Other supplied articles remain pending.

Three synthetic tests passed. Matching marginal ranges does not imply joint convex-hull coverage: training (0,0),(1,1), test (0,1). Noisy Gaussian conditioning does not force latent values to equal observations: prior variance 1, noise variance .25, observed value 2 gives mean 1.6 and variance .2. UL/K is dimensionless for velocity U, length L and diffusivity K; this does not supply an observed K or establish dynamic similarity.

Consequences: retain an explicit noisy observation model; evaluate joint support and local density within training folds; compare physically justified dimensionless features against raw standardized features before selecting a neural architecture. Covariance truncation is not persistent homology, and a covariance-based inverse solver is not automatically Bayesian posterior sampling. Do not infer transport coefficients from unsupported station derivatives. No new empirical fit, topology calculation, or promoted manuscript is claimed.

PICKLE Table 2 reports Gaussian subsampled cKLI-theta error .014 versus PINN .072. The prose's '414% smaller' is not a valid percentage reduction: these table values imply 80.56% lower error. Verify equations and percentages instead of copying them. Its noisy-conditioning discussion and noiseless numerical tests must not be conflated.

Buckingham Pi Table 11 reports jet-fuel sMAPE 16.5 for the neural model and 17.8 for the dimensionless elastic-net alternative. Representation deserves an ablation independent of architecture; these are literature experiments, not CEAR results.
"""
    (out/'reading_and_method.md').write_text(note,encoding='utf-8')
    tex=r"""\subsection{Physics-informed representation checks}
The synthetic transfer checks distinguish dimensional consistency from joint support and noisy conditioning from exact interpolation. Equal marginal ranges do not imply membership in the joint training convex hull. With prior variance one, observation-noise variance 0.25 and observation two, Gaussian conditioning gives latent mean 1.6 and variance 0.2. These are mathematical checks, not fitted CEAR results.

Before neural optimization, compare physically justified dimensionless representations and covariance-based alternatives on protected common folds. Retain the observation model and report predictive loss separately from field and topological sensitivity. The literature basis is Tartakovsky et al., DOI 10.1016/j.jcp.2020.109904, and Oppenheimer et al., DOI 10.1016/j.jcp.2022.111810. This fragment is staged, not inserted into the master manuscript.
"""
    (out/'R10_physics_gate.tex').write_text(tex,encoding='utf-8')
    return result

if __name__=='__main__':
    print(json.dumps(run('met/R10_physics_gate'),indent=2))
