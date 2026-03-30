def evaluar_ruta(costo, ruta):

    if len(ruta) > 6:
        costo += 5

    transbordos = len(ruta) - 1
    costo += transbordos * 0.5

    return costo