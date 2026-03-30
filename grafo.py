import heapq

class Grafo:
    def __init__(self):
        self.nodos = {}

    def agregar_arista(self, origen, destino, costo):
        if origen not in self.nodos:
            self.nodos[origen] = []
        if destino not in self.nodos:
            self.nodos[destino] = []

        self.nodos[origen].append((destino, costo))
        self.nodos[destino].append((origen, costo))

    def dijkstra(self, inicio, fin):
        cola = [(0, inicio, [])]
        visitados = set()

        while cola:
            (costo, nodo, ruta) = heapq.heappop(cola)

            if nodo in visitados:
                continue

            ruta = ruta + [nodo]
            visitados.add(nodo)

            if nodo == fin:
                return costo, ruta

            for vecino, peso in self.nodos.get(nodo, []):
                if vecino not in visitados:
                    heapq.heappush(cola, (costo + peso, vecino, ruta))

        return float("inf"), []