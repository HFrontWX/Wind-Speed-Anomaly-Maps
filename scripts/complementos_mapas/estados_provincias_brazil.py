import geopandas as gpd

url = "https://naturalearth.s3.amazonaws.com/10m_cultural/ne_10m_admin_1_states_provinces.zip"

gdf = gpd.read_file(url)

# Filtrar Brazil
brazil = gdf[gdf['admin']=='Brazil']

brazil.to_file("/home/gerli/hweather/anomalias_trimestrales/data/departamentos.gpkg", layer="brazil", driver="GPKG")