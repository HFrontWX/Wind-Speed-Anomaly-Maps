from dotenv import load_dotenv
import os
from pathlib import Path

# ruta absoluta al .env basado en la carpeta del script
dotenv_path = Path(__file__).parent / "global_var.env"

load_dotenv(dotenv_path = dotenv_path)


def inputs_monthly_means():
   # load_dotenv(dotenv_path = "global_var.env")


    variables = dict()

    
    variables['DIRIN_MONTHLY_DATA'] = os.getenv('DIRIN_MONTHLY_DATA')

    variables['DIROUT_MONTHLY_DATA'] = os.getenv('DIROUT_MONTHLY_DATA')

    variables['MONTH'] = os.getenv('MONTH')

    variables['YEAR'] = os.getenv('YEAR')

    print(variables)

    return variables

def inputs_monthly_anomalies():
    
    variables = dict()
    
    #Directory of the monthly climatology 
    variables['DIRIN_MONTHLY_CLIMATOLOGY'] = os.getenv('DIRIN_MONTHLY_CLIMATOLOGY')

    #Directory of the monthly mean
    variables['DIROUT_MONTHLY_DATA'] = os.getenv('DIROUT_MONTHLY_DATA')

    #Output directory of the anomaly data
    variables['DIROUT_MONTHLY_ANOMALY'] = os.getenv('DIROUT_MONTHLY_ANOMALY')

    variables['MONTH'] = os.getenv('MONTH')

    variables['YEAR'] = os.getenv('YEAR')

    return variables

    
def inputs_monthly_graphs():

    variables = dict()

    variables['DIROUT_MONTHLY_ANOMALY'] = os.getenv('DIROUT_MONTHLY_ANOMALY')

    variables['DIROUT_MONTHLY_GRAPH'] = os.getenv('DIROUT_MONTHLY_GRAPH')

    variables['MONTH'] = os.getenv('MONTH')

    variables['YEAR'] = os.getenv('YEAR')

    variables['DIRIN_HILLSHADE'] = os.getenv('DIRIN_HILLSHADE')
    
    return variables






