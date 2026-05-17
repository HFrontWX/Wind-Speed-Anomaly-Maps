import pandas as pd
from funciones_lectura import lee_credenciales
import cdsapi
import os
import datetime
import time 

def log(msg):
    timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    line = f"[{timestamp}] {msg}"
    print(line)  # también lo muestra en consola
    with open("log.txt", "a") as f:
        f.write(line + "\n")


def create_query_era5(date):

    '''
    Esta es una funcion que recibe una fecha para descargar
    las componentes de viento a 100 metros de altura.
    La request de copernicus5
    '''
    request = {
        "product_type": ["reanalysis"],
        "variable": [
            "100m_u_component_of_wind",
            "100m_v_component_of_wind"
        ],
        "year": [date['year']],
        "month": [date['month']],
        "day": [date['day']],
        "time": [
            "00:00", "01:00", "02:00",
            "03:00", "04:00", "05:00",
            "06:00", "07:00", "08:00",
            "09:00", "10:00", "11:00",
            "12:00", "13:00", "14:00",
            "15:00", "16:00", "17:00",
            "18:00", "19:00", "20:00",
            "21:00", "22:00", "23:00"
        ],
        "data_format": "grib",
        "download_format": "unarchived",
        "area": [16, -90, -58, -28] #Region de argentina
    }

    return request
  

def prepara_fecha(fecha):


    year_clear = str(fecha.year)
    month_clear = f"{fecha.month:02d}"
    day_clear = f"{fecha.day:02d}"

    fecha_clear = dict()

    fecha_clear['year'] = year_clear
    fecha_clear['month'] = month_clear
    fecha_clear['day'] = day_clear

    return fecha_clear


def lista_fechas(start_date,end_date):

    '''
    Recibe dos fechas 

    Devuelve un listado de fechas diarias entre ese periodo
    '''

    lista_diaria = pd.date_range(start_date,end_date,freq='d')

    return lista_diaria



def conexion_al_cliente():

    '''
    Funcion para conectarse al cliente de copernicus
    Devuelve un cliente
    '''

    log('Leyendo credenciales....')

    credenciales = lee_credenciales()

    log('Conectando a cliente....')

    client = cdsapi.Client(url=credenciales['url'],
                       key=credenciales['key'])
    
    return client




def bucle_consultas(dates,outpath):

    dataset = "reanalysis-era5-single-levels"

    client = conexion_al_cliente()

    for date in dates:

        date_clear = prepara_fecha(date)

        file_out = f"{outpath}/{date.date()}.grib"

        # Si ya existe NO re-descargar
        if os.path.isfile(file_out):

            log(f"Ya existe {file_out}, se salta.")

            continue

        log(f'Realizando consulta del ...{date.date()}')

        request = create_query_era5(date_clear)

        # ---------- RETRIES ----------
        max_retries = 5

        for attempt in range(max_retries):

            try:
                client.retrieve(dataset, request).download(file_out)

                log(f"Consulta del {date.date()} completada!")
                break  # salir del retry loop

            except Exception as e:
                log(f"Error en {date.date()} (intento {attempt+1}/{max_retries}): {e}")

                if attempt < max_retries - 1:
                    wait = 10*(attempt+1)
                    log(f"⌛ Reintentando en {wait} segundos...")
                    time.sleep(wait)
                else:
                    log(f" Error permanente en {date.date()}, se continúa con el siguiente.")



      #  client.retrieve(dataset, request).download(file_out)

       # print(f'Consulta del {date} completada!')

