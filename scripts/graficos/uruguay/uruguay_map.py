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
from ...procesamiento.tools import quarter
from ...complementos_mapas.tools import titulos
from ..inputs_var import variables_para_plot


#--------------------------Inputs-------------------------------------------
q_selected,year_selected,folder_in,folder_out = variables_para_plot()

#Necesario para abrir el dataset de anomalias
#q_selected = "Q4"

#year_selected = "2024"

#Ruta del dataset de anomalias
#folder_in = "/home/gerli/hweather/output/anomalias_trimestrales/2024"

#Ruta del plot
#folder_out = "/home/gerli/hweather/output/pngs/Q4_2024"



#------------------------
print('Procesando datos para: ',q_selected,' ',year_selected)

months = quarter(q_selected)[1]
acron_sp,enum = titulos(q_selected)

print('Nombre en ingles: ',months,' ',year_selected)
print('Nombre en espaniol: ',enum,' Trimestre ',year_selected)

#----------------------Outpath-------------------------------------------
path_out_graph = folder_out + "/wind_map_anomaly_" +months +"_"+ year_selected+ "_uruguay.png"

#Ruta de anomalias de viento del trimestre
path_anomalia = folder_in + "/ws_anom_" + months + "_"+ year_selected +".nc"



#--------------------------Paths----------------------------------------

#Ruta de hillshade (topografia, sombras) (NO CAMBIA)
path_hillshade = '/home/gerli/hweather/anomalias_trimestrales/data/hillshade.tif'

#Ruta de limites geograficos de uruguay (NO CAMBIA)
path_topo = '/home/gerli/hweather/anomalias_trimestrales/data/uruguay/estados_provincias.gpkg'

#Ruta de carpeta de estilo de letras (NO CAMBIA)
folder_letras = "/home/gerli/Descargas/Playfair_Display/static"


#--------------------Abrimos los datasets----------------------------------------
ds_anom = xr.open_dataset(path_anomalia)

country = gpd.read_file(path_topo, layer="uruguay")

with rasterio.open(path_hillshade) as src:
    hillshade = src.read()          # (bands, y, x)
    extent = src.bounds   

#--------------Seleccionamos la variable de anomalias, subset y rotacion------------------
var = f"wind_anom_rel_{months}_{year_selected}"

wind_anom_rel = ds_anom[var]

#Nos aseguramos de que este en la correcta proyeccion
wind_anom_rel = wind_anom_rel.rio.write_crs("EPSG:4326")

wind_country = wind_anom_rel.rio.clip(country.geometry, country.crs,drop=True,all_touched=True)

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
letras = glob.glob(folder_letras+'/*.ttf')
prop = fm.FontProperties(fname=letras[0])


#-------Limites para plotear el mapa-----------------------------------------------
# límites reales del mapa
xmin, xmax = -65, -50
ymin, ymax = -37, -25

# Longitudes y latitudes deseadas
lons = np.arange(-60, -53, 1)
lats = np.arange(-35, -30, 1)

# margen interno (en grados)
pad_x = 2.0
pad_y = 2.0

grid_xmin = xmin + pad_x
grid_xmax = xmax - pad_x
grid_ymin = ymin + pad_y
grid_ymax = ymax - pad_y

####################################################################################
#-------------PLOT-------------------------------------------------
#---------------------------------------------------------------------------------
#-----------------------------------------------------------------------------------
###############################################################################
rot= 0
fig= plt.figure(figsize=(20, 12))
# Fondo de relieve


ax = fig.add_axes([0.05, 0.12, 0.9, 0.8], projection=ccrs.PlateCarree())

ax.set_extent([-59.5+0.5, -53+2., -35.5-1, -29.5+0.6], crs=ccrs.PlateCarree())


# Líneas verticales (longitudes)
for lon in lons:
    if grid_xmin <= lon <= grid_xmax:
        ax.plot(
            [lon, lon],
            [grid_ymin, grid_ymax],
            transform=ccrs.PlateCarree(),
            color="gray",
            linewidth=0.8,
            alpha=0.5,
            zorder=2,
            linestyle='--'
        )

# Líneas horizontales (latitudes)
for lat in lats:
    if grid_ymin <= lat <= grid_ymax:
        ax.plot(
            [grid_xmin, grid_xmax],
            [lat, lat],
            transform=ccrs.PlateCarree(),
            color="gray",
            linewidth=0.8,
            alpha=0.5,
            zorder=2,
            linestyle='--'
        )
###-----------------------------------
#Latitudes 
ax.text(
    -51.3,
    -31,
    "31°S",
    va = 'center',
    ha="center",
    fontsize=7,
    color="black",
    transform=ccrs.PlateCarree()
)

ax.text(
    -51.7,
    -32,
    "32°S",
    va = 'center',
    ha="center",
    fontsize=7,
    color="black",
    transform=ccrs.PlateCarree()
)

ax.text(
    -52.3,
    -33,
    "33°S",
    va = 'center',
    ha="center",
    fontsize=7,
    color="black",
    transform=ccrs.PlateCarree()
)

ax.text(
    -53.2,
    -34,
    "34°S",
    va = 'center',
    ha="center",
    fontsize=7,
    color="black",
    transform=ccrs.PlateCarree()
)

#Longitudes
ax.text(
    -54,
    -34.7,
    "54°O",
    va = 'center',
    ha="center",
    fontsize=7,
    color="black",
    rotation=rot,
    transform=ccrs.PlateCarree()
)

ax.text(
    -55,
    -35,
    "55°O",
    va = 'center',
    ha="center",
    fontsize=7,
    color="black",
    rotation=rot,
    transform=ccrs.PlateCarree()
)

ax.text(
    -56,
    -35,
    "56°O",
    va = 'center',
    ha="center",
    fontsize=7,
    color="black",
    rotation=rot,
    transform=ccrs.PlateCarree()
)

ax.text(
    -57,
    -34.7,
    "57°O",
    va = 'center',
    ha="center",
    fontsize=7,
    color="black",
    rotation=rot,
    transform=ccrs.PlateCarree()
)

ax.text(
    -58,
    -34.5,
    "58°O",
    va = 'center',
    ha="center",
    fontsize=7,
    color="black",
    rotation=rot,
    transform=ccrs.PlateCarree()
)
#---------------------------------------------------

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
ax.add_feature(cfeature.OCEAN, facecolor="aliceblue", zorder=2)

#CAPA 4----------- PROVINCIAS O DEPARTAMENTOS
country.boundary.plot(ax=ax, edgecolor='gray', linewidth=0.4, transform=ccrs.PlateCarree(),zorder=3)


#------------------------------------TITULOS 
ax.text(
    0.05, 0.98,
    "URUGUAY",
    transform=ax.transAxes,
    fontsize=25,
    fontweight="bold",
    fontproperties=prop,
    ha="left",
    va="top",
    color="#111111",
        path_effects=[
        pe.withStroke(linewidth=5, foreground="snow")
    ]
)


ax.text(
    0.05, 0.94,
    f"Anomalías de la \nVelocidad Media del Viento \n{enum} Trimestre {year_selected} ({acron_sp})",
    transform=ax.transAxes,
    fontsize=18,
    fontweight="bold",
    fontproperties=prop,
    ha="left",
    va="top",
    color="#111111",
        path_effects=[
        pe.withStroke(linewidth=5, foreground="snow")
    ]
)

#-------------------Leyendas-----------------
#Descripcion de los datos y periodos de referencia 
#ax.text(
 #   0.05, 0.25,
  #  "Fuente: ERA5 (ECMWF)\n"
   # "Resolución: 0.25° × 0.25°\n"
   # "Periodo de referencia: 1991–2020\n"
    #"Variable: Velocidad media \ndel viento a 100m de altura",
    #fontproperties=prop,
    #transform=ax.transAxes,
    #fontsize=11,
    #color="#111111",
    #ha="left",
    #va="bottom",
    #zorder=9
#)
ax.text(
    0.67, 0.12,
    r"Fuente: $\bf{ERA5\ (ECMWF)}$" "\n"
    r"Resolución: $\bf{0.25^\circ \times 0.25^\circ}$" "\n"
    r"Periodo de referencia: $\bf{1991–2020}$" "\n"
    r"Variable: $\bf{Velocidad\ media}$" "\n"
    r"$\bf{del\ viento\ a\ 100\ m}$",
    transform=ax.transAxes,
    linespacing=1.5,   # 👈 controla separación vertical
    fontproperties=prop,
    fontsize=11,
    color="#111111",
    ha="left",
    va="bottom",
    zorder=9
)


ax.text(
    0.67, 0.06,
    r"Autor: $\bf{Lic.\ Fernando\ Huaranca}$" "\n",
    fontproperties=prop,
    transform=ax.transAxes,
    linespacing=0.5,   # 👈 controla separación vertical
    fontsize=11,
    color="#111111",
    ha="left",
    va="bottom",
    zorder=10
)

#Barra de colores
cax = inset_axes(
    ax,
    width="70%",      # ancho relativo al eje
    height="1%",      # alto de la barra
    loc="lower center",  # posición dentro del mapa
    borderpad=2       # separación del borde
)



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
    "Anomalía de la velocidad del viento @100m [%]",
    fontsize=8,
    pad=1.05
)

# Estilo de ticks
cbar.ax.tick_params(
    axis="x",
    which="both",
    bottom=False,
    top=False,
    labelbottom=True,
    length=0,
    labelsize=4
)
cbar.set_ticks(ticks)
cbar.set_ticklabels([str(t) for t in ticks])


#Datos Personales, seccion debajo
ax.text(
    0.5, 0.005,
    "e-mail: fhuaranca99@gmail.com | celular: 1131123833 | linkedin: fernando-huaranca | Buenos Aires, Argentina 2026",
   # fontproperties=prop,
    transform=ax.transAxes,
    fontsize=5,
    color="gray",
    ha="center",
    va="bottom",
    zorder=11
)

plt.savefig(path_out_graph,dpi=600,bbox_inches='tight')
