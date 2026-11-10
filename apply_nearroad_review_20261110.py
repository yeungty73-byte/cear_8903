from pathlib import Path
import hashlib,json
ROOT=Path(__file__).resolve().parent
BEFORE='a04e304ab4bf1b96735b34adf63805b4b13d199749906a16645aed2a9b7a7b44'
AFTER='a71cc7d18cfa521278fa7a878f51310d863b2fda5dcd49306169a15f7dd9e259'
PATCHES=[('\\dl{\\textsc{Oath} \\Dax{4} (range). PM$_{2.5}$ mass shows little or no trend with distance from a road, and ultrafine number reaches background 300~m downwind by day.}{\\cite{karner2010}; \\cite{zhu2002}}', '\\dl{\\textsc{Oath} \\Dax{4} (range). Near-road gradients depend on pollutant and normalization; particle-number findings do not establish a PM$_{2.5}$ mass gradient.}{\\cite[pp.~5339--5342]{karner2010}; \\cite{zhu2002}}\n\\dl{\\textsc{Sensitivity.} For edge-normalized PM$_{2.5}$, Karner et al. report disagreement between ANOVA and rank-based comparisons and a declining smoothed curve.}{\\cite[p.~5340, Table~4]{karner2010}; background location and averaging interval can flatten or steepen the apparent gradient.}'), ("\\bibitem{owen2025} R. C. Owen, D. K. Heist, M. G. Snyder, R. Miller, L. Kent, M. Buechlein, and E. Carr, ``Incorporation of RLINE into AERMOD: an update and evaluation for mobile source applications,'' \\emph{Journal of the Air \\& Waste Management Association}, vol.~75, 2025. doi:10.1080/10962247.2024.2447458.", "\\bibitem{owen2025} R. C. Owen, D. K. Heist, M. G. Snyder, R. Miller, L. Kent, M. Buechlein, and E. Carr, ``Incorporation of RLINE into AERMOD: an update and evaluation for mobile source applications,'' \\emph{Journal of the Air \\& Waste Management Association}, vol.~75, no.~4, pp.~304--321, 2025. doi:10.1080/10962247.2024.2447458.")]
NOTES={'READING': '\n## NR20261110: near-road benchmark and normalization\n\nKarner, Eisinger and Niemeier (2010), Environmental Science & Technology 44(14), 5334-5344, doi:10.1021/es100008x: all eleven PDF pages were converted to text; graph and radius used the full text, with direct examination of pp.5339-5342. Page 5340 and Table 4 report test disagreement for edge-normalized PM2.5; pp.5340-5342 explain background and averaging-period effects. The abstract alone does not justify a universal no-gradient premise. Native graph: 54 nodes, 588 edges, all exported; radius 2.266; six selected paragraphs; phrase coverage is not comprehension coverage.\n\nOwen et al. (2025), Journal of the Air & Waste Management Association 75(4), 304-321, doi:10.1080/10962247.2024.2447458, sections 2-3 examined through PMC. Idaho Falls contributed to dispersion-curve development, so fitting it is a development benchmark, not independent validation. Caltrans 99 uses 30-minute tracer observations; Idaho Falls uses 15-minute averages. The EPA dataset DOI 10.23719/1531138 has no downloadable distribution and gives access routes; do not treat its public metadata flag as staged numerical data. No new paper requested: the existing Owen citation is retained and its issue/pages completed.\n', 'METHOD': "\n## NR20261110: scoped correction and benchmark decision\n\nBaseline: e8dae9ebf72722b2b5ac1de43fda5bf073eec6cb. Attached TeX SHA256 a04e304ab4bf1b96735b34adf63805b4b13d199749906a16645aed2a9b7a7b44; attached PDF SHA256 58c49aa029e34f3c2b6b0ab93179aa6eb7edaa2ec1da026a6ed17e365e306672 (87 pages). The current manuscript already distinguishes row lag from source time, Gaussian from aggregated Student-t transitions, and descriptive annual means from annual inference. Its Figure 10 is the dynamic count-coupling panel, not the annual PM plot. Do not restart those completed audits from an older handoff.\n\nUpdated the range premise to the literature's normalization-dependent result, leaving empirical estimates, labels, figures and scientific grades unchanged. Canonical sampler hh_physics_joint_t_v2.py still uses one scale per aggregate gap and grid-centre probabilities plus clipped within-cell jitter; these are not an exact hourly Student-t transition or an exact continuous phi conditional. This source inspection does not quantify any Savannah posterior error. The separate joint-v3 repair and sampler-only pilot concern a different implementation and must not be overwritten as though absent.\n\nDecision: preserve CEAR's empirical synthesis; add a bounded controlled-tracer benchmark after acquiring actual observations, release rates, receptor geometry, meteorology, interval definitions and censoring metadata. Reproduce published deterministic predictions first; Bayesian calibration is an extension, assessed on whole held-out experimental periods/days. Do not substitute PM mass or satellite columns for particle-number or ground-level tracer measurements. Do not force a positive effect or use topology to bypass failed likelihood checks. No empirical refit, compile, complete visual QA, model repair, bulk download or API spend occurred in this increment.\n"}
def run(root=ROOT):
    paths=[root/'hh_preliminary_analysis.tex']+[root/'literature'/(k+'_NOTES_v1.md') for k in NOTES]
    if not all(p.is_file() and not p.is_symlink() for p in paths):raise RuntimeError('Expected local source and both principal notes')
    original={p:p.read_bytes() for p in paths}
    text=original[paths[0]].decode('utf-8').replace('\r\n','\n')
    digest=hashlib.sha256(text.encode()).hexdigest()
    if digest not in [BEFORE,AFTER]:raise RuntimeError('Manuscript changed; refuse overwrite')
    if digest==BEFORE:
        for old,new in PATCHES:
            if text.count(old)!=1:raise RuntimeError('Replacement anchor changed')
            text=text.replace(old,new,1)
    if hashlib.sha256(text.encode()).hexdigest()!=AFTER:raise RuntimeError('Unexpected revised source')
    updates={paths[0]:text}
    for p,(kind,entry) in zip(paths[1:],NOTES.items()):
        t=original[p].decode('utf-8').replace('\r\n','\n')
        heading=entry.strip().splitlines()[0]
        if heading in t and entry.strip() not in t:raise RuntimeError('Note heading collision')
        updates[p]=t if entry.strip() in t else t+entry
    backup=root/'.git'/'NR20261110_backup';backup.mkdir(parents=True,exist_ok=True)
    for p,b in original.items():
        dest=backup/(p.name+'.'+hashlib.sha256(b).hexdigest()[:12])
        if not dest.exists():dest.write_bytes(b)
    try:
        for p,t in updates.items():p.write_bytes(t.encode('utf-8'))
    except BaseException:
        for p,b in original.items():p.write_bytes(b)
        raise
    print(json.dumps({'tex_updated':digest==BEFORE,'principal_notes_appended':True,'compiled':False,'empirical_refit':False,'tex_sha256':AFTER}))
if __name__=='__main__':run()
