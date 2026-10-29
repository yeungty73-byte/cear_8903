# In-place figure consolidation; no statistical refit or publication.
from pathlib import Path
import argparse,ast,hashlib,json,os,subprocess,sys
PINS={'hh_style.py':'c996347fb9c6fc0af9a3461eb5a8eb305c4788c8','hh_figures.py':'392b8327297b61d534d66f7611e3db417dad8169','hh_figures_v2.py':'2b7c52c21803c559d1447a454e2adad18cf08c7d','hh_figures_v3.py':'d173e4884c144b8f371ecae93af8d160369f9a7f','hh_figures_v2_run.py':'c04fcdbcf51110819651ba7ee65731b48916f5da','hh_fig_met_equivalence.py':'8f08f51e712934820e2e07158de6f400dc61e725','fig_weekly_cycle.py':'f021d11201e5d7f92e89435ded76b528a7f73813','hm53_weekly_figure.py':'c9c72967d8ccf96afed22df33915256227ff1c4e','hh_map.py':'c199f171ec821e7e42c621a58c2d7ea09624be58','hh_model.py':'3aafef556b582267f3c59bc0dead6a43859e340a'}
def gitsha(s):
 b=s.encode();return hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()
def once(s,a,b):
 if s.count(a)!=1:raise ValueError('Ambiguous or missing patch anchor:'+a[:90])
 return s.replace(a,b,1)
def replace_function(s,name,new):
 nodes=[n for n in ast.parse(s).body if isinstance(n,(ast.FunctionDef,ast.AsyncFunctionDef)) and n.name==name]
 if len(nodes)!=1:raise ValueError('Expected one function:'+name)
 n=nodes[0];lines=s.splitlines(keepends=True);return ''.join(lines[:n.lineno-1])+new.rstrip()+'\n'+''.join(lines[n.end_lineno:])
SAVE_CHECKED=r'''def save_checked(fig, stem, dpi=300):
    'Automated print QA precedes PDF/PNG replacement; not human visual QA.'
    from pathlib import Path
    import os, tempfile
    stem = Path(stem)
    stem.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix='.figure_candidate_', dir=stem.parent) as td:
        pdf = Path(td) / (stem.name + '.pdf')
        png = Path(td) / (stem.name + '.png')
        fig.savefig(pdf)
        fig.savefig(png, dpi=dpi)
        rows = audit([str(pdf)])
        if not rows or any(flagged(row) for row in rows):
            raise ValueError('Automated PDF QA failed; existing figure retained: ' + str(stem))
        os.replace(pdf, stem.parent / (stem.name + '.pdf'))
        os.replace(png, stem.parent / (stem.name + '.png'))
    return rows
'''
MAP_LAYER=r'''def adjusted_geometry(ax):
    'Display staged HM79 inputs; no invented connector or exposure footprint.'
    import json
    from pathlib import Path
    import geopandas as gpd
    from shapely.geometry import LineString
    from shapely.ops import transform
    import hm77_overlay_core as G
    root = Path(D)
    paths = ['open_data/sagis/savannah_neighborhoods.geojson',
             'met/receptor_polygon_geometry_v1.csv', 'met/route_lines_by_station_v2.jsonl']
    for name in paths:
        p = root / name
        if not p.exists() or getattr(p.stat(),'st_file_attributes',0) & 0x441000:
            raise ValueError('Required local geometry unavailable: ' + name)
    meta = pd.read_csv(root / paths[1])
    polygons, checks = G.select_polygons(json.loads((root / paths[0]).read_text(encoding='utf-8')), meta.polygon.tolist())
    inverse = lambda x,y,z=None: (np.asarray(x)/G.KX+G.LON0, np.asarray(y)/G.KY+G.LAT0)
    original = [transform(inverse,p) for p in polygons.values()]
    gpd.GeoSeries(original, crs=4326).boundary.plot(ax=ax,color=EMER,linewidth=1.0,zorder=4)
    rows = [json.loads(x) for x in (root/paths[2]).read_text(encoding='utf-8').splitlines() if x.strip()]
    if len({str(r['station']) for r in rows}) != len(rows): raise ValueError('Duplicate stored route ID')
    for r in rows:
        g=LineString(r['coords'])
        if g.is_empty or not g.is_valid: raise ValueError('Invalid stored route')
        x,y=g.xy; ax.plot(x,y,color=AMBER_L,lw=3.2,zorder=6,path_effects=CASE_INK)
        p=g.interpolate(.5,normalized=True);label(ax,(p.x,p.y),'Stored route '+str(r['station']),10,10,size=FS)
    target={'ogeecheeton':'Ogeecheeton/Dawes Avenue','hudson':'Hudson Hill/Bayview','woodville':'Woodville'}
    for site,name in target.items():
        m=meta[meta.polygon==name]
        if len(m)!=1:raise ValueError('Ambiguous comparison centroid')
        lon,lat=float(m.iloc[0].centroid_lon),float(m.iloc[0].centroid_lat);sla,slo=SITES[site]
        ax.plot([lon,slo],[lat,sla],color=GREY,lw=.8,ls=':',zorder=8)
        ax.plot(lon,lat,marker='x',ms=8,color=GREY,mew=1.5,zorder=9)
    return len(polygons), len(rows)
'''
def plan(texts):
 out=dict(texts);s=out['hh_style.py'];s=once(s,'    rows = []\n    for f in paths:',"    paths = list(paths)\n    if not paths: raise ValueError('No PDFs selected for audit')\n    rows = []\n    for f in paths:")
 start=s.index('            pg = pdf.pages[0]; W, H = pg.width, pg.height');end=s.index('    return rows',start)
 body=s[start:end].split('\n',1)[1].replace('row = dict(fig=f,','row = dict(fig=f, page=page_number,')
 s=s[:start]+'            for page_number, pg in enumerate(pdf.pages, 1):\n                W, H = pg.width, pg.height\n'+''.join('    '+line if line.strip() else line for line in body.splitlines(keepends=True))+s[end:]
 s=once(s,'if __name__ == "__main__":',SAVE_CHECKED+'\nif __name__ == "__main__":');out['hh_style.py']=s
 for name,signature,dest in [('hh_figures.py','def save(fig, name):','os.path.join(D,name)'),('hh_figures_v2.py','def save(fig, name, outdir="."):','os.path.join(outdir,name)'),('hh_figures_v3.py','def save(fig, name, out="."):','os.path.join(out,name)')]:
  new=signature+'\n    try:\n        if qa(fig, name): raise ValueError("Layout QA failed: " + name)\n        import hh_style\n        hh_style.save_checked(fig, '+dest+')\n        print("wrote", name)\n        return True\n    finally:\n        plt.close(fig)\n'
  out[name]=replace_function(out[name],'save',new)
 out['hh_figures_v2_run.py']=once(out['hh_figures_v2_run.py'],'hh_style.audit()','hh_style.rc_audit()')
 out['hh_figures_v2.py']=once(out['hh_figures_v2.py'],'try:\n    import hh_style; hh_style.apply()\nexcept ImportError:\n    pass','import hh_style; hh_style.apply()')
 out['hh_figures_v2.py']=out['hh_figures_v2.py'].replace('labelsize=6.5','labelsize=hh_style.MIN_PT').replace('fontsize=6.5','fontsize=hh_style.MIN_PT')
 out['hh_figures_v3.py']=out['hh_figures_v3.py'].replace('fontsize=7.0','fontsize=hh_style.MIN_PT')
 out['hh_fig_met_equivalence.py']=replace_function(out['hh_fig_met_equivalence.py'],'main',"def main(out='.'):\n    from hh_figures_v3 import fig_met\n    return fig_met(out=out)\n")
 out['hh_fig_met_equivalence.py']=once(out['hh_fig_met_equivalence.py'],"try:\n    import hh_style; hh_style.apply()\nexcept ImportError:\n    pass","import hh_style; hh_style.apply()")
 out['fig_weekly_cycle.py']=replace_function(out['fig_weekly_cycle.py'],'draw',"def draw(A, E, out='fig_weekly_cycle.pdf'):\n    from pathlib import Path\n    from hm53_weekly_figure import draw as draw_nonstacked\n    A=A.copy(); E=E.copy()\n    A['series']=A['series'].astype(str);E['road']=E['road'].astype(str)\n    draw_nonstacked(A,E,Path(out))\n    return out\n")
 s=out['hm53_weekly_figure.py'];s=once(s," fig.savefig(out);fig.savefig(str(Path(out).with_suffix('.png')),dpi=160);plt.close(fig)\n row=hh_style.audit([str(out)])[0]\n if hh_style.flagged(row):raise ValueError('Figure geometry gate failed; do not integrate')\n return row"," try:\n  rows=hh_style.save_checked(fig,Path(out).with_suffix(''),dpi=160)\n finally:\n  plt.close(fig)\n return rows[0]")
 out['hm53_weekly_figure.py']=s
 s=out['hh_map.py'];start=s.index('    if not got:\n');end=s.index('    return got',start);s=s[:start]+"    # No implicit online basemap fetch; --fetch is explicit.\n"+s[end:]
 s=replace_function(s,'connector','def connector():\n    raise RuntimeError("Live connector lookup retired; use staged counted-route geometry")\n')
 start=s.index('    con = connector()\n');end=s.index('    ax.plot(P[1], P[0], marker="*"',start);s=s[:start]+'    adjusted_geometry(ax)\n'+s[end:]
 s=once(s,'def main():',MAP_LAYER+'\ndef main():');s=s.replace('carrier corridors and connector','HPMS context and stored counted-road segments')
 s=once(s,'    ax.legend(handles=h,',"    h += [patches.Patch(fc='none',ec=EMER,label='Municipal neighbourhood boundaries'),\n          plt.Line2D([],[],marker='x',color=GREY,ls=':',label='Comparison centroid and link to sensor')]\n    ax.legend(handles=h,")
 start=s.index('    n = qa(fig, "fig_map")\n');end=s.index('\nif __name__',start)
 s=s[:start]+'    try:\n        if qa(fig, "fig_map"): raise ValueError("Map layout QA failed; existing map retained")\n        hh_style.save_checked(fig, os.path.join(D,"fig_map"), dpi=250)\n    finally:\n        plt.close(fig)\n'+s[end:]
 s=s.replace('the Brampton Road Connector, carrier corridors,','stored counted-road segments, municipal boundaries,');out['hh_map.py']=s
 old=[line for line in out['hh_model.py'].splitlines() if line.startswith('D = ')]
 if len(old)!=1:raise ValueError('Ambiguous model root')
 out['hh_model.py']=once(out['hh_model.py'],old[0],'D = os.path.dirname(os.path.abspath(__file__)) + os.sep')
 s=out['hh_map.py'];tree=ast.parse(s)
 if isinstance(tree.body[0],ast.Expr) and isinstance(tree.body[0].value,ast.Constant) and isinstance(tree.body[0].value.value,str):
  node=tree.body[0];lines=s.splitlines(keepends=True);doc='Study geography on locally staged layers. Municipal boundaries and stored counted-road lines use the HM79 inputs. Sensor positions and comparison centroids are distinguished. No approximate connector is drawn; no implicit network fetch. The TEMPO overlay remains a legacy descriptive field contrast,not a posterior exposure surface. Explicit --fetch retains the separate basemap download operation. Shared automated print QA precedes file replacement;human visual QA and caption reconciliation remain separate.'
  s=repr(doc)+'\n'+''.join(lines[node.end_lineno:])
 out['hh_map.py']=s
 s=out['fig_weekly_cycle.py'];start=s.find('import sys, os,');start=max(start,0)
 out['fig_weekly_cycle.py']='# Delegates to the existing HM53 non-stacked display of unchanged legacy summaries.\n# No new refit or posterior claim. Shared print QA precedes file replacement.\n'+s[start:]
 s=out['hh_fig_met_equivalence.py'];node=ast.parse(s).body[0]
 if isinstance(node,ast.Expr):s=repr('Compatibility entry point for hh_figures_v3.fig_met;one implementation owns fig_met_equivalence output.')+'\n'+''.join(s.splitlines(keepends=True)[node.end_lineno:])
 out['hh_fig_met_equivalence.py']=s
 for name,s in out.items():compile(s,name,'exec')
 return out

def main(a):
 if not Path('.git').is_dir():raise ValueError('Run at CEAR repository root')
 texts={};raws={}
 for name,pin in PINS.items():
  p=Path(name)
  if getattr(p.stat(),'st_file_attributes',0)&0x441000:raise ValueError('Not staged:'+name)
  raw=p.read_bytes();s=raw.decode('utf-8').replace('\r\n','\n')
  if gitsha(s)!=pin:raise ValueError('Source changed;review before patch:'+name)
  texts[name]=s;raws[name]=raw
 revised=plan(texts);dest=Path('met/method_figure_audit');dest.mkdir(parents=True,exist_ok=True)
 import difflib
 diff=''.join(''.join(difflib.unified_diff(texts[n].splitlines(True),revised[n].splitlines(True),fromfile='a/'+n,tofile='b/'+n)) for n in texts)
 (dest/'consolidation.diff').write_text(diff,encoding='utf-8')
 if a.apply:
  backup=Path('.git/method_figure_backups');backup.mkdir(exist_ok=True)
  for name,raw in raws.items():
   if Path(name).read_bytes()!=raw:raise ValueError('Concurrent source change:'+name)
  applied=[]
  try:
   for name,raw in raws.items():
    bp=backup/(hashlib.sha256(raw).hexdigest()+'_'+name)
    if not bp.exists():bp.write_bytes(raw)
    Path(name).write_bytes(revised[name].encode());applied.append(name)
  except BaseException:
   for name in applied:Path(name).write_bytes(raws[name])
   raise
 receipt=dict(status='SOURCE_CONSOLIDATION_APPLIED' if a.apply else 'PATCH_PREVIEW_ONLY',files=list(texts),models_refitted=False,figures_rendered=False,manuscript_changed=False,visual_QA=False,published=False,all_analytics_updated=False,warning='HM79 historic receipts retain their original source hashes;drawing changes do not rewrite those receipts')
 (dest/'consolidation_execution.json').write_text(json.dumps(receipt,indent=2),encoding='utf-8')
 cmd=[sys.executable,'cear_methods_figures_audit.py']
 if a.history:cmd+=['--history-contents']
 subprocess.run(cmd,check=True);print(json.dumps(receipt,indent=2))
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--apply',action='store_true');p.add_argument('--history',action='store_true');main(p.parse_args())
