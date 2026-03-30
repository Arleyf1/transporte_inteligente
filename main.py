from grafo import Grafo
from conocimiento import evaluar_ruta

def construir_sistema():
    g = Grafo()

    g.agregar_arista("A", "B", 5)
    g.agregar_arista("A", "C", 10)
    g.agregar_arista("B", "D", 3)
    g.agregar_arista("C", "D", 1)
    g.agregar_arista("D", "E", 2)
    g.agregar_arista("B", "E", 15)

    return g


def mejor_ruta(grafo, origen, destino):
    costo, ruta = grafo.dijkstra(origen, destino)
    costo_ajustado = evaluar_ruta(costo, ruta)
    return costo_ajustado, ruta


# 👇 ESTA PARTE ES LA MÁS IMPORTANTE
if __name__ == "__main__":
    grafo = construir_sistema()

    origen = input("Ingrese punto de origen: ")
    destino = input("Ingrese punto destino: ")

    costo, ruta = mejor_ruta(grafo, origen, destino)

    print("\nMejor ruta:")
    print(" -> ".join(ruta))
    print("Costo:", costo)