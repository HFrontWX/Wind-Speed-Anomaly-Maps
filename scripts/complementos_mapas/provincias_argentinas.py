#Este codigo realiza una correccion de un shapefile de provincias argentinas y es utilizado
#posteriormente a su vez que estados_provincias_argentina.py. La razon es que tiene 
#mejor definidos los limites de la region


#Librerias
import geopandas as gpd

##
ruta_provincias = r'/home/gerli/hweather/complementos_mapas/drive-download-20251220T174747Z-1-001/PROVINCIAS.shp'
file_out = "/home/gerli/hweather/anomalias_trimestrales/data/argentina/limites_provincias.gpkg"


provincias = gpd.read_file(ruta_provincias)

provincias["NAM"] = (
    provincias["NAM"]
    .str.encode("latin1")
    .str.decode("utf-8")
)



provincias_dict = {
    "CORRIENTES": "CORRIENTES",
    "CHACO": "CHACO",
    "ENTRE RÍOS": "ENTRE RÍOS",
    "MISIONES": "MISIONES",
    "BUENOS AIRES": "BUENOS AIRES",
    "SANTIAGO DEL ESTERO": "SANTIAGO DEL ESTERO",
    "SAN LUIS": "SAN LUIS",
    "SAN JUAN": "SAN JUAN",
    "SALTA": "SALTA",
    "MENDOZA": "MENDOZA",
    "LA RIOJA": "LA RIOJA",
    "LA PAMPA": "LA PAMPA",
    "JUJUY": "JUJUY",
    "CATAMARCA": "CATAMARCA",
    "SANTA CRUZ": "SANTA CRUZ",
    "RÍO NEGRO": "RÍO NEGRO",
    "CHUBUT": "CHUBUT",
    "CIUDAD AUTÓNOMA DE BUENOS AIRES": "CIUDAD AUTÓNOMA DE BUENOS AIRES",
    "CÓRDOBA": "CÓRDOBA",
    "FORMOSA": "FORMOSA",
    "SANTA FE": "SANTA FE",
    "NEUQUÉN": "NEUQUÉN",
    "TUCUMÁN": "TUCUMÁN",
    "TIERRA DEL FUEGO, ANTÁRTIDA E ISLAS DEL ATLÁNTICO SUR":
        "TIERRA DEL FUEGO, ANTÁRTIDA E ISLAS DEL ATLÁNTICO SUR"
}

# Diccionario de regiones con sus provincias
regiones_provincias = {
    "NOA": ["JUJUY","SALTA","CATAMARCA","SANTIAGO DEL ESTERO","TUCUMÃ\x81N","LA RIOJA"],
    "NEA": ["CORRIENTES","CHACO","FORMOSA","MISIONES"],
    "LIT":["ENTRE RÃ\x8dOS","SANTA FE"],
    "CEN": ["SAN LUIS","CÃ\x93RDOBA"],
    "CUYO": ["SAN JUAN","MENDOZA"],
    "BSAS": ["BUENOS AIRES"],
    "COM":["LA PAMPA","RÃ\x8dO NEGRO","NEUQUÃ\x89N"],
    "PAT":["CHUBUT","TIERRA DEL FUEGO","SANTA CRUZ","ANTÃ\x81RTIDA E ISLAS DEL ATLÃ\x81NTICO SUR'"]
}


# Crear columna 'region' en el GeoDataFrame
def asignar_region(provincia):
    for region, provs in regiones_provincias.items():
        if provincia.upper() in provs:
            return region
    return None

provincias["region"] = provincias["GNA"].combine_first(provincias["NAM"])  # usar nombre correcto
provincias["region"] = provincias["region"].apply(asignar_region)

provincias = provincias.to_crs("EPSG:4326")



provincias.to_file(
    file_out,
    layer="provincias",
    driver="GPKG"
)
