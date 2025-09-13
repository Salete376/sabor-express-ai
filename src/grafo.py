import networkx as nx
import pandas as pd
from geopy.distance import geodesic

def criar_grafo(df):
    G = nx.Graph()

    for _, row in df.iterrows():
        G.add_node(row['id'], pos=(row['latitude'], row['longitude']))

    for i, row1 in df.iterrows():
        for j, row2 in df.iterrows():
            if i < j:
                origem = (row1['latitude'], row1['longitude'])
                destino = (row2['latitude'], row2['longitude'])
                distancia = geodesic(origem, destino).meters
                G.add_edge(row1['id'], row2['id'], weight=distancia)

    return G
