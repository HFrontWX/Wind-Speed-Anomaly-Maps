#Librerias------------------------------------------------
import rasterio
from rasterio.transform import Affine
import xarray as xr
import numpy as np
from matplotlib.colors import LightSource
from rasterio.windows import from_bounds
import geopandas as gpd
import cartopy.feature as cfeature
from matplotlib.colors import LinearSegmentedColormap
import rioxarray 


#Ruta de la topografia del mundo
path_topografia = "/home/gerli/hweather/anomalias_trimestrales/data/topografia_sudamerica/ETOPO_2022_v1_60s_N90W180_bed.tif"

#File de salida
outpath = '/home/gerli/hweather/anomalias_trimestrales/data/hillshade.tif'

#Cargamos solamente la region de sudamerica
with rasterio.open(path_topografia) as src:
    minx, miny, maxx, maxy = -80, -58, -50, -16
    window = from_bounds(minx, miny, maxx, maxy, src.transform)

    topo = src.read(1, window=window)
    transform = src.window_transform(window)

#Reconstruccion de coordenadas reales
ny, nx = topo.shape

x = transform.c + np.arange(nx) * transform.a
y = transform.f + np.arange(ny) * transform.e   # e es negativo

#Crear un Dataarray georeferenciado

topo_da = xr.DataArray(
    topo,
    coords={"y": y, "x": x},
    dims=("y", "x"),
    name="elevation"
).rio.write_crs("EPSG:4326")

#Crear mascara de tierra eliminando oceanos----------------------------------------

#Mascara de tierra
land = cfeature.NaturalEarthFeature("physical", "land", "10m")

#La cargamos en formato geodataframe
land_gdf = gpd.GeoDataFrame(
    geometry=list(land.geometries()),
    crs="EPSG:4326"
)

#Mascara de topografia solo en continentes, tierra
topo_land = topo_da.rio.clip(land_gdf.geometry, land_gdf.crs)


#Extraemos las latitudes y longitudes maximas de topo_land
x_min_topo_land = topo_land.x.min()

#Definicion del colormap
gray_soft = LinearSegmentedColormap.from_list(
    "gray_soft",
    ["gainsboro", "lightgray", "silver", "darkgrey"]
   #["darkgrey", "silver", "lightgray", "gainsboro"]

)

#Creacion del Hillshade
ls = LightSource(azdeg=315, altdeg=45)

#Calculo del hillshade
hillshade = ls.shade(
    np.nan_to_num(topo_land.values, nan=0),  # ← ESTA ES LA CLAVE    cmap=plt.cm.Greys,
    vert_exag=0.25,
    cmap=gray_soft,
    blend_mode='overlay'
)

print(hillshade.shape)

# hillshade es un array (ny, nx, 3) → RGB
height, width, bands = hillshade.shape

with rasterio.open(
    outpath,
    "w",
    driver="GTiff",
    height=height,
    width=width,
    count=4,                     # RGB
    dtype=hillshade.dtype,
    crs="EPSG:4326",
    transform=transform,
) as dst:
    for i in range(4):
        dst.write(hillshade[:, :, i], i + 1)
