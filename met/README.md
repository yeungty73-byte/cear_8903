# met/

Terrain and land-cover inputs for the HH study box (lon -81.33..-80.78, lat 31.94..32.27).

| file | source | produced by | committed |
|---|---|---|---|
| site_elevation_epqs.csv | USGS Elevation Point Query Service (3DEP dynamic service), 2026-10-06 | hh_terrain_pull.py epqs | yes |
| site_terrain_10m.csv | 3DEP 1/3 arc-second DEM, OpenTopography /API/usgsdem (USGS10m), 2026-10-06; elevation, mean slope, relief within 1 and 3 km, downhill aspect of the 1 km gradient | hh_terrain_pull.py terrain | yes |
| dem_3dep_10m_box.tif | same pull, 63,633,402 B | hh_terrain_pull.py dem | no (Dropbox mirror) |
| hillshade_10m_box.png | derived from the DEM, az 315 / alt 45, 3x vertical exaggeration, 5940x3564 | hh_terrain_pull.py terrain | no (Dropbox mirror); a downsampled copy may be committed as basemap_hillshade.png for fig_map |
| nlcd_LndCov_2025_box.tif, site_z0_by_sector.csv | Annual NLCD C1.2 (pending) | hh_terrain_pull.py nlcd / z0 | z0 csv yes, raster no |
| sagis_*.geojson | SAGIS OpenNeighborhoods_SAV MapServer layers 11 and 9 (pending) | hh_sagis_pull.py | yes once pulled |

The 10 m DEM agrees with EPQS to within 0.1 m at all four receptors.
