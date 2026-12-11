import networkx as nx
from database.dao import DAO
from model.rotta import Rotta


FATTORE_STRADA = {
    "autostrada" : 1.0,
    "statale" : 1.5,
    "sterrata" : 2.0,
}

class Model:
    def __init__(self):
        """Definire le strutture dati utili"""
        # TODO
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
        # Implementato - vedere il return meglio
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
        # Implementato - controllare i vari return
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
    # TODO
