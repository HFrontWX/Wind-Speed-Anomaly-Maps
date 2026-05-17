from ..tools_means import wind_speed,months_selection
from dask.diagnostics import ProgressBar



def create_monthly_dataset(ds,month,year,folder_out):
    
    #Algo que no estaria mal y que quizas para futuras modificaciones es que
    #filtre por mes y año de seleccion y que no dependa de que los archivos que
    #le des correspodan a ese año
    ds_subset = ds.sel(time=ds['time.month'].isin([month]))

    ws = wind_speed(ds_subset)

    V_subset_monthly = ws.mean("time")

    #Ejecutamos el calculo
    exporta_promedios_mensuales(dataset = V_subset_monthly,
                                     number = month,
                                     year=year,
                                     folder_out = folder_out)
    


def exporta_promedios_mensuales(dataset,number,year,folder_out):


    #Generamos documentacion sobre nuestro xrArray
    dataset = dataset.rename("wind speed")

    name_month,acronym,month_number = months_selection(number,format_month='numeric')
    
    dataset.attrs = {
        "long_name": "Campo de velocidad media de viento a 100m de altura",
        "time_period": f"{name_month}_{year}",
        "units": "m s-1",
        "created_by": "Huaranca Fernando",
        "institution": "Henry Front WX (independent climate analysis project)",
        "source": "ERA5 reanalysis (Copernicus)"
    }

    file_out = folder_out + "/ws100_mean_" + acronym + "_" + year+ ".nc"



    print('Exportando a:')
    print(file_out)

    with ProgressBar():
        dataset.to_netcdf(file_out)
  
    print('Climatologia de: ',name_month,' ha sido generada con exito!')
