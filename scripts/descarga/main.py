from tools_to_query import lista_fechas,bucle_consultas
from funciones_lectura import lee_credenciales

#----Definimos los datos que queremos descargar
start_date = "2026-04-26"
end_date = "2026-04-30"

#Definimos la carpeta de salida de los datos
outpath = "/home/gerli/hweather/anomalias_mensuales/data/ERA5/year_2026"

dates = lista_fechas(start_date=start_date,end_date=end_date)


bucle_consultas(dates=dates,outpath=outpath)


print('Proceso finalizado!')