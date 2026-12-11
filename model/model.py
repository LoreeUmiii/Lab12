import networkx as nx
from database.dao import DAO
from model.rotta import Rotta


# Variabile globale per il calcolo per i pesi
FATTORE_STRADA = {
    "autostrada" : 1.0,
    "statale" : 1.5,
    "sterrata" : 2.0,
}

class Model:
    def __init__(self):
        """Definire le strutture dati utili"""
        # Implementato
        self.G = nx.Graph()


    def build_weighted_graph(self, year: int):
        """
        Costruisce il grafo pesato dei magazzini considerando solo le rotte con campo `anno` <= year passato
        come argomento.
        Il peso del grafo è dato dal prodotto "distanza * fattore_strada"
        """
        # Implementato...

        # pulisco quello che avevo prima
        self.G.clear()
        rotte = DAO.get_all_rotte(year)

        for rotta in rotte:
            s1 = rotta.id_magazzino1
            s2 = rotta.id_magazzino2

            if s1 is not None and s2 is not None:
                self.G.add_node(s1)
                self.G.add_node(s2)

                fattore_strada = FATTORE_STRADA.get(rotta.tipo_strada.strip().lower(), 1.0)
                peso = float(rotta.distanza) * fattore_strada

                if self.G.has_edge(s1, s2):
                    if peso < self.G[s1][s2]["weight"]:
                        self.G[s1][s2]["weight"] = peso
                        self.G[s1][s2]["rotta"] = rotta
                else:
                    self.G.add_edge(s1, s2, weight=peso, rotta=rotta)

        return self.G

    def get_edges_weight_min_max(self):
        """
        Restituisce min e max peso degli archi nel grafo
        :return: il peso minimo degli archi nel grafo
        :return: il peso massimo degli archi nel grafo
        """
        # Implementato
        if self.G.number_of_nodes() == 0:
            return None,None
        # list comprehension:
        pesi = [ dati["weight"] for s1,s2,dati in self.G.edges(data=True) ]

        """ Metodo meno compatto
        pesi = []
        for s1, s2, dati in self.grafo.edges(data=True):
            pesi.append(dati["weight"])
        min_peso = min(pesi)
        max_peso = max(pesi) """

        return min(pesi), max(pesi)



    def count_edges_by_threshold(self, soglia):
        """
        Conta il numero di archi con peso < soglia e > soglia
        :param soglia: soglia da considerare nel conteggio degli archi
        :return minori: archi con peso < soglia
        :return maggiori: archi con peso > soglia
        """
        # Implementato
        minori = 0
        maggiori = 0
        for s1,s2, edge in self.G.edges(data=True):
            peso = edge["weight"]
            if peso < soglia:
                minori += 1
            elif peso > soglia:
                maggiori += 1
        return minori, maggiori

    """Implementare la parte di ricerca del cammino minimo"""
    # Implementato...

    # Prende il grafo con archi sopra una certa soglia
    def path_by_soglia(self, soglia):
        grafo_soglia = nx.Graph()
        grafo_soglia.add_nodes_from(self.G.nodes(data=True))

        for s1, s2, pesi in self.G.edges(data=True):
            if pesi["weight"] > soglia:
                grafo_soglia.add_edge(s1, s2, **pesi)

        return grafo_soglia

    # Funzioni cammino minimo:

    # 1. Dijkstra:
    def minimum_path_with_dijkstra(self, soglia):

        grafo_soglia = self.path_by_soglia(soglia)
        best_path = []
        best_weigth = float("inf")

        for source in grafo_soglia.nodes():
            costo, percorsi = nx.single_source_dijkstra(grafo_soglia, source, weight="weight")
            for target, dist in costo.items():
                percorso = percorsi.get(target, [])
                if len(percorso) >= 3 and dist < best_weigth:
                    best_path = percorso
                    best_weigth = dist

        if not best_path:
            return [], None
        return best_path, best_weigth

    # 2. Recursive - dfs method
    def minimum_path_with_recursion(self, soglia):
        grafo_soglia = self.path_by_soglia(soglia)
        best_state = {"path": [], "weigth": float("inf")}

        def _dfs(current, visited, current_path, current_weigth):
            if current_weigth >= best_state["weigth"]:
                return

            if len(current_path) >= 3 and current_weigth < best_state["weigth"]:
                best_state["weigth"] = current_weigth
                best_state["path"] = current_path.copy()

            for neighbour in grafo_soglia.neighbors(current):
                if neighbour not in visited:
                    edge_weigth = grafo_soglia[current][neighbour]["weight"]
                    visited.add(neighbour)
                    current_path.append(neighbour)

                    _dfs(neighbour, visited, current_path, current_weigth + edge_weigth)

                    current_path.pop()
                    visited.remove(neighbour)

        for start_node in grafo_soglia.nodes():
            _dfs(start_node, {start_node}, [start_node], 0.0)

        if not best_state["path"]:
            return [], None
        return best_state["path"], best_state["weigth"]


    # Formattazione
    def format_path_edges(self, path: list):
        """Formatta gli archi e i relativi pesi lungo un cammino di nodi."""
        if len(path) < 2:
            return []
        dettagli = []
        for i in range(len(path) - 1):
            u, v = path[i], path[i + 1]
            peso = self.G[u][v]["weight"]
            dettagli.append(f"{u} -> {v} (peso: {peso:.2f})")
        return dettagli