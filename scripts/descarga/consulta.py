def create_query_era5(date):

    '''
    Esta es una funcion que recibe una fecha para descargar
    las componentes de viento a 100 metros de altura.
    '''
    request = {
        "product_type": ["reanalysis"],
        "variable": [
            "100m_u_component_of_wind",
            "100m_v_component_of_wind"
        ],
        "year": ["1991"],
        "month": ["01"],
        "day": ["01"],
        "time": [
            "00:00", "01:00", "02:00",
            "03:00", "04:00", "05:00",
            "06:00", "07:00", "08:00",
            "09:00", "10:00", "11:00",
            "12:00", "13:00", "14:00",
            "15:00", "16:00", "17:00",
            "18:00", "19:00", "20:00",
            "21:00", "22:00", "23:00"
        ],
        "data_format": "grib",
        "download_format": "zip",
        "area": [-20, -180, -58, 180] #Region de argentina
    }

    return request
  