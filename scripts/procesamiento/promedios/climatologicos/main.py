#Librerias 
import numpy as np
import glob
from natsort import natsorted
from .tools_climate import create_monthly_climatology_dataset
from ...promedios.tools_means import combine_datasets
#----
#-------------INPUTS--------------------------
#Carpeta donde se encuentran los .grib
folder_in = "/home/gerli/hweather/anomalias_mensuales/data/ERA5/long_term_1991_2020"

#Carpeta de salida de los archivos 
folder_out = "/home/gerli/hweather/anomalias_mensuales/data/productos/monthly_climatology_1991_2020"

#Meses
months = np.arange(1,13,1)

#--------------------------------------
print('Carpeta de input:', folder_in)
print('Carpeta  de archivo salida: ',folder_out)
print('Los meses elegidos son:',months)
#---------

#Levantamos los archivos .grib. Puede que se agregue basura
print('Leyendo archivos sin filtrar')
Files_sin_filtrar = glob.glob(folder_in+'/*.grib')

#Lista vacia para almacenar files filtrados
Files = []

print('Filtrando archivos...')
#Bucle para limpiar los files
for file in Files_sin_filtrar:
    if not file.endswith('.idx'):
        Files.append(file)

print('Limpieza de archivos terminada')

#Ordenar los archivos cronologicamente
Files = natsorted(Files)


#Creas un dataset con todos los documentos
print('Creando dataset combinado...')

ds = combine_datasets(Files)

#-----Calculos---------
print('Dataset combinado creado con exito!')


for month in months:

    print('Ejectuando calculo para el mes: ',month)

    create_monthly_climatology_dataset(ds,month,folder_out)

print('Todas las climatologias se han calculado con exito!')

