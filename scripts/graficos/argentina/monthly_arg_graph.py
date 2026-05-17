#Librerias---------------------------------------------------------------------
import xarray as xr
import glob
import numpy as np
import cartopy.feature as cfeature
from mpl_toolkits.axes_grid1.inset_locator import inset_axes
import matplotlib.ticker as mticker
from matplotlib.colors import BoundaryNorm
import geopandas as gpd
import matplotlib.pyplot as plt
import cartopy.crs as ccrs
import matplotlib.patheffects as pe
import rasterio
from matplotlib import font_manager as fm
from ..func_read_var_graph import read_monthly_graph_variables
from ...procesamiento.promedios.tools_means import months_selection

folderin_wind_anomaly,folderout_graphs,m_selected,year,path_hillshade = read_monthly_graph_variables()
print('Estas son las variables de arg')
print(m_selected)

month_name,acronym,number_month  = months_selection(m_selected)

month_plot = month_name.capitalize()

#--------------------------Paths----------------------------------------

#Ruta de anomalias de viento 
path_anomalia = f"/home/gerli/hweather/anomalias_mensuales/data/productos/monthly_anomalies/ws_anom_{acronym}_{year}.nc"

#Ruta de limites geograficos de argentina (lo unico que deberia cambiar por pais) (NO CAMBIA)
path_topo = '/home/gerli/hweather/anomalias_trimestrales/data/argentina/estados_provincias.gpkg'

#Ruta de limites provinciales (se ve mejor para el recorte del viento)
path_provincias = '/home/gerli/hweather/anomalias_trimestrales/data/argentina/limites_provincias.gpkg'

#--------------------------------------------------------------------------

#--------------------Abrimos los datasets----------------------------------------
ds_anom = xr.open_dataset(path_anomalia)

country = gpd.read_file(path_topo, layer="argentina")

with rasterio.open(path_hillshade) as src:
    hillshade = src.read()          # (bands, y, x)
    extent = src.bounds   


provincias = gpd.read_file(path_provincias,layer="provincias")

#-------------------------------------------------
var = f'wind_anom_rel_{acronym}_{year}'
wind_anom_rel = ds_anom[var]

#-----------------------


#Nos aseguramos de que este en la correcta proyeccion
wind_anom_rel = wind_anom_rel.rio.write_crs("EPSG:4326")

#El recorte lo hacemos con provincias en vez de con el pais
wind_country = wind_anom_rel.rio.clip(provincias.geometry, provincias.crs,drop=True,all_touched=True)

#Seleccionamos los datos de hillshade y movemos las variables para poder graficarlas
hillshade_img = np.moveaxis(hillshade, 0, -1)


#------------Normalizacion de colores para el plot y tickets-------------------------

levels= np.arange(-15,16,1)

cmap = plt.cm.RdBu_r.copy()
cmap.set_bad(color='white')

norm = BoundaryNorm(
    boundaries=levels,
    ncolors=cmap.N,
    extend='both'
)

ticks = np.array([
    -15, -13, -11, -9, -7, -5, -3, -1,0,
     1,  2,  3,  4,  5,  6,  7,  8,  9,
    11, 13, 15
])

#--------Letras para el grafico----------------------------------------------------


###########################################################################################
#############################---------PLOT------------------#########################
#####################################################################################

fig= plt.figure(figsize=(20, 12))

ax = fig.add_axes([0.05, 0.12, 0.9, 0.8], projection=ccrs.PlateCarree())

ax.set_extent([-80, -50, -58, -16], crs=ccrs.PlateCarree())


#-----------CAPAS------------
#CAPA 1 ---------- Hillshade
ax.imshow(
    hillshade_img,
    extent=[extent.left,extent.right,extent.bottom,extent.top],
    origin="upper",
    transform=ccrs.PlateCarree(),
    zorder=0
)

#CAPA 2------------Capa de anomalias de viento
 
# Usamos pcolormesh para visualizar el campo de GHI
pc = ax.contourf(wind_country.longitude, wind_country.latitude,wind_country, 
                 cmap=cmap,norm=norm, transform=ccrs.PlateCarree(),levels=levels,extend='both',
                 zorder=1,alpha=0.7)

#CAPA 3------------ Océano
ax.add_feature(cfeature.OCEAN, facecolor="#0b0f12", zorder=2)

#CAPA 4----------- PROVINCIAS O DEPARTAMENTOS
country.boundary.plot(ax=ax, edgecolor='gray', linewidth=0.2, transform=ccrs.PlateCarree(),zorder=3)

#CAPA 5

#IMPORTANTE SI QUERES RECUPERARLOO------
#gl = ax.gridlines(
   # draw_labels=True,
   # linewidth=0.5,
   # color="gray",
  #  alpha=0.5,
 #   linestyle="--"
#)

#gl.top_labels = False
#gl.right_labels = False

#gl.xlocator = mticker.FixedLocator(np.arange(-70, -50, 5))
#gl.ylocator = mticker.FixedLocator(np.arange(-55, -20, 5))

#gl.xlabel_style = {"size": 6, "color": "#FFFFFF"}
#gl.ylabel_style = {"size": 6, "color": "#FFFFFF"}

# CLAVE → entran hacia adentro SIN achicar el mapa
#gl.xpadding = -42
#gl.ypadding = -12

from matplotlib.patches import FancyBboxPatch

# posición y tamaño del bloque
x0, y0 = 0.03, 0.91
width, height = 0.35, 0.1



ax.text(
    x0 + 0.02,
    y0 + height - 0.02,
    "ARGENTINA \n" \
    "WIND SPEED ANOMALY",
    transform=ax.transAxes,
    fontsize=22,
    fontweight="bold",
    fontproperties='monserrat',
    color="white",
    ha="left",
    va="top",
    zorder=11
)

ax.text(
    x0 + 0.02,
    y0 - 0.02,
    f"{month_plot} {year}",
    transform=ax.transAxes,
    fontsize=15,
    fontproperties='monserrat',
    color="white",
    ha="left",
    va="bottom",
    zorder=11
)

ax.text(
    0.6, 0.19,
    r"$\bf{SOURCE: ERA5\ (ECMWF)}$" "\n"
    r"$\bf{WIND\ MEAN\ SPEED\ AVERAGED}$"  "\n"
    r"$\bf{AT\ 100\ M\ HEIGHT.}$" "\n"
    r"$\bf{RESOLUTION:\ 0.25^\circ \times 0.25^\circ}$" "\n"
    r"$\bf{LONG-TERM\ AVERAGED\ PERIOD: 1991–   2020}$" "\n"   
      "\n"
    r"LICENSE: Copernicus C3S - CC BY 4.0" "\n"
    r"DOI: 10.24381/cds.adbb2d47" "\n"
    r"Generated using Copernicus Climate" "\n"
    r"Change Service (C3S) information." "\n"
    r"Neither the European Commission nor" "\n"
    r"ECMWF is responsible for any use" "\n"
    r"that may be made of this data.",
    transform=ax.transAxes,
    linespacing=1.5,   # 👈 controla separación vertical
    fontproperties='monserrat',
    fontsize=6,
    color="#FFFFFF",
    ha="left",
    va="bottom",
    zorder=9
)


ax.text(
    0.6, 0.08,
    r"$\bf{FERNANDO\ HUARANCA}$" "\n",
    fontproperties='monserrat',
    transform=ax.transAxes,
    linespacing=1.5,   # 👈 controla separación vertical
    fontsize=8,
    color='white',
    ha="left",
    va="bottom",
    zorder=10
)

ax.text(
    0.6, 0.068,
    r"$\bf{MSc. \ Atmospheric \ Sciences}$" "\n",
    fontproperties='monserrat',
    transform=ax.transAxes,
    linespacing=1.5,   # 👈 controla separación vertical
    fontsize=6,
    color='white',
    ha="left",
    va="bottom",
    zorder=10
)

#Barra de colores
cax = inset_axes(
    ax,
    width="90%",      # ancho relativo al eje
    height="1%",      # alto de la barra
    loc="lower center",  # posición dentro del mapa
    borderpad=3       # separación del borde
)

#cax.set_facecolor("#0b0f12")

# ---- TICKS CADA 2 UNIDADES ----

# Colorbar
cbar = plt.colorbar(
    pc,
    cax=cax,
    orientation="horizontal",
    ticks=ticks
)


# Título arriba
cbar.ax.set_title(
    "WIND SPEED ANOMALY @100M [%]",
    fontsize=8,
    fontweight="bold",
    pad=1.05,
    color= '#FFFFFF'
)

# Estilo de ticks
cbar.ax.tick_params(
    axis="x",
    which="both",
    bottom=False,
    top=False,
    labelbottom=True,
    length=0,
    labelsize=8,
    labelcolor="#FFFFFF"
)

cbar.set_ticks(ticks)
cbar.set_ticklabels([str(t) for t in ticks])


#Datos Personales, seccion debajo
ax.text(
    0.5, 0.005,
    "e-mail: fhuaranca99@gmail.com | cellphone: +5491131123833 | linkedin: fernando-huaranca | Buenos Aires, Argentina 2026",
   # fontproperties=prop,
    fontproperties='monserrat',
    transform=ax.transAxes,
    fontsize=6,
    color="#FFFFFF",
    ha="center",
    va="bottom",
    zorder=13
)

file_out = folderout_graphs + '/windmap_anomaly_' + acronym + '_'+year+'_argentina.png'

plt.savefig(file_out,dpi=600,bbox_inches='tight')