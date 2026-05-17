from scripts.procesamiento.promedios.mensuales.main import main as promedios_mensuales
from scripts.procesamiento.anomalias.main import main as anomalias_mensuales
from scripts.graficos.all_maps import main as plotear_anomalias
#tenes que correr aca todo
print('a')
def pipeline():
    print('Ejectuando promedios mensuales')
    promedios_mensuales()
    anomalias_mensuales()
    plotear_anomalias()
    print('termino')

if __name__ == "__main__":
    pipeline()