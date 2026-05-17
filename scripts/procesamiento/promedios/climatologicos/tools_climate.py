import xarray as xr
import numpy as np
from dask.diagnostics import ProgressBar
from ..tools_means import wind_speed,months_selection



def exporta_promedios_climatologicos(dataset,number,folder_out):


    #Generamos documentacion sobre nuestro xrArray
    dataset = dataset.rename("wind speed")

    name_month,acronym_en,month_number = months_selection(number,format_month='numeric')
    
    dataset.attrs = {
        "long_name": "Campo de velocidad media de viento a 100m de altura",
        "time_period": f"{name_month}",
        "units": "m s-1",
        "reference_period": "1991-2020",
         "created_by": "Huaranca Fernando",
        "institution": "Henry Front WX (independent climate analysis project)",
        "source": "ERA5 reanalysis (Copernicus)"
    }

   

    file_out = folder_out + '/ws100_climatology__'+acronym_en+'.nc'

    print('Exportando a:')
    print(file_out)

    with ProgressBar():
        dataset.to_netcdf(file_out)
  
    print('Climatologia de: ',name_month,' ha sido generada con exito!')



#def period_to_acronym(name_month):

 #   acronym = name_month[0:3]

  #  return acronym


#def number_to_month(month_number):

   # months = {'1':'January',
    #          '2':'February',
     #         '3':'March',
      #        '4':'April',
       #       '5':'May',
        #      '6':'June',
         #     '7':'July',
          #    '8':'August',
           #   '9':'September',
            #  '10':'October',
             # '11':'November',
              #'12':'December'}
    
   # month_number = str(month_number)
    #name_month = months[month_number]

    #acronym = period_to_acronym(name_month)

    #return name_month,acronym



    

def create_monthly_climatology_dataset(ds,month,folder_out):
    
    ds_subset = ds.sel(time=ds['time.month'].isin([month]))

    ws = wind_speed(ds_subset)

    V_subset_clima = ws.mean("time")

    #Ejecutamos el calculo
    exporta_promedios_climatologicos(dataset = V_subset_clima,
                                     number = month,
                                     folder_out = folder_out)
    



