import numpy as np
import xarray as xr
from natsort import natsorted

def from_name_months_to_numbers(m):

    diccionario_meses = {'jan':1,
                         'feb':2,
                         'mar':3,
                         'apr':4,
                         'may':5,
                         'jun':6,
                         'jul':7,
                         'aug':8,
                         'sep':9,
                         'oct':10,
                         'nov':11,
                         'dec':12
                        }
                         
    numbers = diccionario_meses[m]
    
    return numbers

def from_number_month_to_name(m):
 
    diccionario_meses = {'M1':'january',
                            'M2':'february',
                            'M3':'march',
                            'M4':'april',
                            'M5':'may',
                            'M6':'june',
                            'M7':'july',
                            'M8':'august',
                            'M9':'september',
                            'M10':'october',
                            'M11':'november',
                            'M12':'december'}
    
    month_selected = diccionario_meses[m]

    return month_selected
        

def period_to_acronym(word):

    #The first three letters of the word January -Jan
    acronym = word[0:3]

    return acronym


def months_selection(m,format_month ='string'):

    '''
    al entrar el nombre deberia modificarlo sin importar si es Jan,jan,january,January,1,2
    '''

    if format_month == 'string':
            

        month_lowercase = m.lower()

        acronym = period_to_acronym(month_lowercase)

        month_number = from_name_months_to_numbers(acronym)

        return month_lowercase,acronym,month_number
    
    elif format_month == 'numeric':


        month_number = 'M'+str(m)

        month_name = from_number_month_to_name(month_number)

        month_lowercase = month_name.lower()

        acronym = period_to_acronym(month_lowercase)

        return month_lowercase,acronym,month_number

    else:
        return 'Cuidado'


#------
    

def wind_speed(dataset):

    '''
    Se recibe un dataset como input.Se seleccionan las variables longitudinal 
    y meridional del viento. Se transforman las componentes a intensidad 
    de viento
    '''

    ws = np.sqrt(dataset.u100**2+dataset.v100**2)

    return ws

def combine_datasets(Files):

    ds = xr.open_mfdataset(Files,combine="by_coords",
                           parallel=True,
                           chunks={
                           "time" : 24*30, #Esto se mantiene igual 
                           "latitude" : 297, #Esto antes era 50  para la reg de arg limitrofe
                           "longitude": 249 #Esto antes era 50 para la reg de arg limitrof
                           })
    
    return ds


def filter_files(Files,year_selected,month_selected):

    Files = natsorted(Files)

    Subset_Files = []

    for file in Files:

        file_with_extension = file.split('/')[-1]
        date = file_with_extension.split('.')[0]
        year_date,month_date,day_date = date.split('-')


        if ((int(year_date) == int(year_selected)) and (int(month_date) == int(month_selected))):
            Subset_Files.append(file)

    return Subset_Files