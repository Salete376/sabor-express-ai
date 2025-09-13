import networkx as nx

def heuristica(u, v, G):
    pos_u = G.nodes[u]['pos']
    pos_v = G.nodes[v]['pos']
    return ((pos_u[0] - pos_v[0])**2 + (pos_u[1] - pos_v[1])**2) ** 0.5

def calcular_rota(G, origem, destino):
    caminho = nx.astar_path(G, origem, destino, heuristic=lambda u, v: heuristica(u, v, G), weight='weight')
    distancia = nx.astar_path_length(G, origem, destino, heuristic=lambda u, v: heuristica(u, v, G), weight='weight')
    return caminho, distancia
