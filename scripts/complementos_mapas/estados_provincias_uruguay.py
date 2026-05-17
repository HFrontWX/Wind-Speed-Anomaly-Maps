import geopandas as gpd

url = "https://naturalearth.s3.amazonaws.com/10m_cultural/ne_10m_admin_1_states_provinces.zip"

gdf = gpd.read_file(url)

# Filtrar chile
uruguay = gdf[gdf['admin']=='Uruguay']

outpath = '/home/gerli/hweather/anomalias_trimestrales/data/uruguay/estados_provincias.gpkg'


uruguay.to_file(outpath, layer="uruguay", driver="GPKG")

print('Proceso finalizado!')