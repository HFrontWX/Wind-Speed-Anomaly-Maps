from dotenv import load_dotenv
import os

load_dotenv()

def lee_credenciales():

    url_copernicus = os.getenv('url')
    key_copernicus = os.getenv('key')

    print('Lectura de credenciales completada!')

    cred = {'url':url_copernicus,'key':key_copernicus}


    return cred