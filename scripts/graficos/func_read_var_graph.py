from ..func_lectura_global import inputs_monthly_graphs
import os
def read_monthly_graph_variables(mode = 'global',local_var_dict = None):

        

    if mode == 'global':
        print('LA FUNCION DE ANOMALIAS DE LECTURA SIRV')
        global_variables = inputs_monthly_graphs()
        print(global_variables)
        

        DIRIN_MONTHLY_ANOMALY = global_variables['DIROUT_MONTHLY_ANOMALY']

        DIROUT_MONTHLY_GRAPH = global_variables['DIROUT_MONTHLY_GRAPH']

        MONTH = global_variables['MONTH']

        YEAR = global_variables['YEAR']

        DIRIN_HILLSHADE = global_variables['DIRIN_HILLSHADE']

        return DIRIN_MONTHLY_ANOMALY,DIROUT_MONTHLY_GRAPH,MONTH,YEAR,DIRIN_HILLSHADE
    
    else:
        #corregir esto
       # folder_in,folder_out,month,year = local_monthly_variables()

        #return folder_in,folder_out,month,year
        print('v2')



