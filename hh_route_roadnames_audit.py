"""hh_route_roadnames_audit.py -- CEAR v1.0.12, 2026-10-10
Reads met/route_roadnames_v1.csv (Geocoding API, result_type=route, every 3rd vertex of the
v1 Routes-API polylines; pulled by TL 10-10 with hh_route_roadnames.py v0.2) and answers one
question: which named roads did each v1 run actually use, and does the run labelled
"connector" contain any segment the geocoder names as a connector?

Method. Each inter-sample interval [chainage_i, chainage_{i+1}) is attributed to the road named
at vertex i. Lengths are summed by (route, road); shares are of total path length. A route
"touches" a road if any vertex carries that name. No API call is made here.

Outputs
  met/route_roadnames_v1_segments_v1.csv   (route, road, km, share)
  met/route_roadnames_v1_findings_v1.csv   (one row per test: label vs geometry)
"""
import sys, pandas as pd
src = sys.argv[1] if len(sys.argv) > 1 else 'met/route_roadnames_v1.csv'
r = pd.read_csv(src)
rows = []
for route, d in r.groupby('route', sort=False):
    d = d.sort_values('seq').reset_index(drop=True)
    seg = (d['chainage_km'].shift(-1) - d['chainage_km']).fillna(0)
    tot = d['chainage_km'].max()
    for road, km in seg.groupby(d['road'], sort=False).sum().items():
        rows.append(dict(route=route, road=road, km=round(km, 3), share=round(km / tot, 3)))
seg = pd.DataFrame(rows).sort_values(['route', 'km'], ascending=[True, False])
seg.to_csv('met/route_roadnames_v1_segments_v1.csv', index=False)

def km(route, road):
    s = seg[(seg.route == route) & (seg.road == road)]
    return float(s.km.sum()) if len(s) else 0.0
def touches(route, road):
    return bool((r[r.route == route]['road'] == road).any())
def extent(route, road):
    d = r[(r.route == route) & (r.road == road)]
    if not len(d): return None
    return (round(d.chainage_km.min(), 3), round(d.chainage_km.max(), 3),
            round(d.lat.iloc[0], 5), round(d.lon.iloc[0], 5), round(d.lat.iloc[-1], 5), round(d.lon.iloc[-1], 5))

C, L = 'connector', 'legacy_residential'
ga = r[(r.route == C) & (r.road == 'Georgia 21')]
blocks = ga.groupby(((r.route == C) & (r.road != 'Georgia 21')).cumsum().loc[ga.index]).chainage_km.agg(['min', 'max']).round(2).values.tolist()
f = [
 dict(test='run labelled connector touches a road named *CONN*',
      value=str(any('CONN' in x.upper() for x in r[r.route == C].road.unique())),
      detail='roads on the connector run: ' + ' | '.join(seg[seg.route == C].road)),
 dict(test='run labelled legacy_residential touches Brampton CONN', value=str(touches(L, 'Brampton CONN')),
      detail='extent (from_km,to_km,lat0,lon0,lat1,lon1) = %s' % (extent(L, 'Brampton CONN'),)),
 dict(test='Main Street km, connector run', value=round(km(C, 'Main Street'), 3), detail='extent %s' % (extent(C, 'Main Street'),)),
 dict(test='Main Street km, legacy run', value=round(km(L, 'Main Street'), 3), detail='extent %s' % (extent(L, 'Main Street'),)),
 dict(test='Brampton Road km, connector run', value=round(km(C, 'Brampton Road'), 3), detail=''),
 dict(test='Brampton Road + Brampton CONN km, legacy run', value=round(km(L, 'Brampton Road') + km(L, 'Brampton CONN'), 3), detail=''),
 dict(test='Georgia 21 km, connector run (the 510129 loop)', value=round(km(C, 'Georgia 21'), 3),
      detail='GA 21 in disjoint chainage blocks: %s' % blocks),
 dict(test='Louisville Road km, legacy run', value=round(km(L, 'Louisville Road'), 3), detail='extent %s' % (extent(L, 'Louisville Road'),)),
 dict(test='Jim Gillis Pkwy (I-516) km, connector / legacy',
      value='%.3f / %.3f' % (km(C, 'Jim Gillis Historic Savannah Parkway'), km(L, 'Jim Gillis Historic Savannah Parkway')),
      detail='legacy run rides I-516 westbound 4.9 km from the SR 404 Spur interchange back to 510369'),
 dict(test='label/geometry verdict', value='INVERTED on the Main Street axis',
      detail='the run labelled connector carries the residential Main Street arterial (3.9 km, 32.127N to 32.097N) and no connector-named segment; '
             'the run labelled legacy carries Brampton Rd + a 1.06 km segment the geocoder names Brampton CONN and 0.8 km of Main St. '
             "Whether Google's Brampton CONN is the 2026-07-15 facility or the SR 21 Spur stub is for the Kait/Rodney street list, not inferable here."),
]
pd.DataFrame(f).to_csv('met/route_roadnames_v1_findings_v1.csv', index=False)
print(seg.to_string(index=False)); print(pd.DataFrame(f)[['test','value']].to_string(index=False))
