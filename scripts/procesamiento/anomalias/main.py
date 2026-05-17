#El main deberia poder levantar datos de la climatologia y el promedio, hacer la 
#resta y crear un dataset 

#Librerias 
import glob
from .func_monthly_anom_read import read_monthly_anom_variables
from ..promedios.tools_means import months_selection
from .func_anom import exporta_anomalias
from .local_conf import local_var_dict

#-------------INPUTS--------------------------


def main():
    print('ALGO')
    print('el codigo de main esta corriendo?')
    #If mode is global the code read the global variables else the local variables
    mode = 'global'

    print('el modo es',mode)

    ####################################################################################


    if mode == 'local':
        #corregir estoCORRERGIRR
       # folder_in, folder_out, m_selected, year_selected = read_monthly_variables(
         #   mode=mode,
        #    local_var_dict=local_var_dict
        #)
        print('elegio local')
    else:

        DIR_CLIMATOLOGY, DIR_MEAN_MONTHLY,folder_out, m_selected, year_selected = read_monthly_anom_variables(
            mode=mode
        )

    print('algo2')
    print(folder_out)
  
    #------------------

    #-------OUTPUT---------------------------
    #Archivo de salida 


    #--------------------------------------
  #  print('Nombre del mes Elegido: ',month_name)
   # print('Numero del mes: ',month_number)
    #print('Año elegido: ',year_selected)
    #print('Carpeta de output: ',folder_out)
    #print('Output del archivo:')

    #-----------------

 
    exporta_anomalias(DIR_CLIMATOLOGY=DIR_CLIMATOLOGY,
                      DIR_MEAN_MONTHLY=DIR_MEAN_MONTHLY,
                      folder_out=folder_out,
                      m_selected=m_selected,
                      year=year_selected)

    print('proceso finalizo!')

if __name__ == "__main__":
    main()