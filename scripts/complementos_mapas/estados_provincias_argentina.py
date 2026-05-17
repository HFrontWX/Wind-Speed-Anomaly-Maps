import geopandas as gpd

url = "https://naturalearth.s3.amazonaws.com/10m_cultural/ne_10m_admin_1_states_provinces.zip"

gdf = gpd.read_file(url)

# Filtrar chile
argentina = gdf[gdf['admin']=='Argentina']

outpath = '/home/gerli/hweather/anomalias_trimestrales/data/argentina/estados_provincias.gpkg'


argentina.to_file(outpath, layer="argentina", driver="GPKG")