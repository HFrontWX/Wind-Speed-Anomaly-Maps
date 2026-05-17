def titulos(q):

    acronimos_spanish = {'Q1':'EFM',
                   'Q2':'AMJ',
                   'Q3':'JAS',
                   'Q4':'OND'}
    
    enumeraciones = {'Q1':'1er',
                   'Q2':'2do',
                   'Q3':'3er',
                   'Q4':'4to'}
    
    acron_sp = acronimos_spanish[q]

    enum = enumeraciones[q]

    
    return acron_sp,enum