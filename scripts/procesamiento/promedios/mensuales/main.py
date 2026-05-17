#Librerias 
import glob
from .tools_monthly import create_monthly_dataset
from ..tools_means import months_selection,combine_datasets,filter_files
from .func_monthly_read import read_monthly_variables
from .local_conf import local_var_dict
#-------------INPUTS--------------------------


def main():
    print('ALGO')
    
    #If mode is global the code read the global variables else the local variables
    mode = 'global'

    print('el modo es',mode)

    ####################################################################################


    if mode == 'local':

        folder_in, folder_out, m_selected, year_selected = read_monthly_variables(
            mode=mode,
            local_var_dict=local_var_dict
        )
        print('elegio local')
    else:

        folder_in, folder_out, m_selected, year_selected = read_monthly_variables(
            mode=mode
        )

    print('algo2')
    print(folder_in)
    print(year_selected)
    print(m_selected)
    #------------------
    month_name,acronym,month_number = months_selection(m_selected)

    #-------OUTPUT---------------------------
    #Archivo de salida 


    #--------------------------------------
    print('Nombre del mes Elegido: ',month_name)
    print('Numero del mes: ',month_number)
    print('Año elegido: ',year_selected)
    print('Carpeta de input:', folder_in)
    print('Carpeta de output: ',folder_out)

    #-----------------

    #Levantamos los archivos .grib
    All_Files = glob.glob(folder_in+'/*.grib')

    Files = filter_files(All_Files,year_selected,month_number)

    #Creas un dataset con todos los documentos
    print('Creando dataset...')

    ds = combine_datasets(Files)

    #-----CalculFos---------
    print('Dataset creado con exito!')

    #Nos quedamos con los meses de interes
    print('Subset de dataset...')


    create_monthly_dataset(ds,month_number,year_selected,folder_out)



    print('proceso finalizo!')

if __name__ == "__main__":
    main()