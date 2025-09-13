from clustering import agrupar_entregas
from grafo import criar_grafo
from roteamento import calcular_rota

import os

print("Diretório atual:", os.getcwd())

def main():
    print("🚀 Iniciando otimização de entregas...")

    caminho_csv = r"C:\Users\samsung\Documents\sabor-express-ai\data\entregas.csv"

    # Clustering (a função já deve salvar o gráfico)
    df = agrupar_entregas(caminho_csv, n_clusters=2)

    # Grafo
    G = criar_grafo(df)

    # Exemplo: calcular rota entre dois pontos
    origem = 1
    destino = 7
    caminho, distancia = calcular_rota(G, origem, destino)

    print(f"Melhor caminho entre {origem} e {destino}: {caminho}")
    print(f"Distância: {distancia:.2f} metros")

if __name__ == "__main__":
    main()



