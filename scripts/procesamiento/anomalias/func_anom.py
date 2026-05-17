import xarray as xr
import numpy as np
from ..promedios.tools_means import months_selection


def exporta_anomalias(DIR_CLIMATOLOGY,DIR_MEAN_MONTHLY,folder_out,m_selected,year):


    #-----------
    def compute_monthly_anomaly(path_climatology_ws100,
        path_monthly_ws100,
        var='wind speed'):

        #Cargamos el campo climatologico de viento a 100m de altura 
        ds_ws100_clima = xr.open_dataset(path_climatology_ws100)

        #Cargamos el promedio de viento de un mes
        ds_ws100_monthly = xr.open_dataset(path_monthly_ws100)

        #Leemos la variable del dataset
        ws100_clima = ds_ws100_clima[var]
        ws100_monthly = ds_ws100_monthly[var]

        anom_ws100_monthly = ws100_monthly - ws100_clima

        anom_ws100_monthly_rel = np.divide(anom_ws100_monthly,ws100_clima) * 100

        return anom_ws100_monthly,anom_ws100_monthly_rel
    

    
    #-----------

    month_name,acronym,number_month = months_selection(m_selected)

    path_mean_climatology = DIR_CLIMATOLOGY + '/ws100_climatology__'+acronym+'.nc'

    path_mean_monthly = DIR_MEAN_MONTHLY  + "/ws100_mean_" + acronym + "_" + year+ ".nc"

    anom_abs,anom_rel = compute_monthly_anomaly(path_mean_climatology,path_mean_monthly)


  

    #Generamos documentacion sobre nuestro xrArray
    anom_ws100_abs = anom_abs.rename("wind_speed_anomaly_absolute")
    anom_ws100_rel = anom_rel.rename("wind_speed_anomaly_relative")


    anom_ws100_abs.attrs = {
        "long_name": "Campo de anomalías mensual de viento a 100m de altura",
        "units": "m s-1",
        "anomaly_type":"absolute",
        "reference_period": "1991-2020",
    }

    anom_ws100_rel.attrs = {
        "long_name": "Campo de anomalías relativas mensuales de viento a 100m de altura",
        "units": "m s-1",
        "anomaly_type":"relative",
        "reference_period": "1991-2020"
    }


    var_one = f"wind_anom_{acronym}_{year}"
    var_two = f"wind_anom_rel_{acronym}_{year}"

    ds = xr.Dataset({
        var_one: anom_ws100_abs,
        var_two: anom_ws100_rel
    })

    ds.attrs = {
    "title": f"Wind anomaly_for_{acronym}_{year}",
    "time_period": f"{month_name} 2025",
    "climatology_period": "1991–2020",
    "created_by": "Huaranca Fernando",
    "institution": "Henry Front WX (independent climate analysis project)",
    "source": "ERA5 reanalysis (Copernicus)",
    }

    file_out = folder_out + '/ws_anom_'+acronym+'_'+year+'.nc'

    print('Exportando a:')
    print(file_out)
    ds.to_netcdf(file_out)

    print('Proceso finalizado!')

