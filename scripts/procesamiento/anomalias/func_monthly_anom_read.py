from ...func_lectura_global import inputs_monthly_anomalies
import os
def read_monthly_anom_variables(mode = 'global',local_var_dict = None):

        

    if mode == 'global':
        print('LA FUNCION DE ANOMALIAS DE LECTURA SIRV')
        global_variables = inputs_monthly_anomalies()
        print(global_variables)
        

        DIRIN_MONTHLY_CLIMATOLOGY = global_variables['DIRIN_MONTHLY_CLIMATOLOGY']

        DIROUT_MONTHLY_DATA = global_variables['DIROUT_MONTHLY_DATA']

        DIROUT_MONTHLY_ANOMALY = global_variables['DIROUT_MONTHLY_ANOMALY']

        MONTH = global_variables['MONTH']

        YEAR = global_variables['YEAR']

        ###----

        ##---
    
        return DIRIN_MONTHLY_CLIMATOLOGY,DIROUT_MONTHLY_DATA,DIROUT_MONTHLY_ANOMALY,MONTH,YEAR
    
    else:
        #corregir esto
        folder_in,folder_out,month,year = local_monthly_variables()

        return folder_in,folder_out,month,year




def local_monthly_variables(local_var_dict):


    folder_in = local_var_dict['folder_in'] 

    folder_out = local_var_dict['folder_out'] 

    #Mes y año
    month = local_var_dict['m_selected']

    year = local_var_dict['year_selected'] 


    return folder_in,folder_out,month,year

