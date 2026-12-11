from model.model import Model

m = Model()
grafo = m.build_weighted_graph(2000)

best_path, best_weigth = m.minimum_path_with_recursion(40)

for arco in m.format_path_edges(best_path):
    print(arco)


path, weigth = m.minimum_path_with_dijkstra(40)

lista = m.format_path_edges(path)
for l in lista:
    print(l)