import pandas as pd
from sklearn.cluster import KMeans
import matplotlib.pyplot as plt
import os

def agrupar_entregas(caminho_csv, n_clusters=2):
    df = pd.read_csv(caminho_csv)
    coords = df[['latitude', 'longitude']]

    kmeans = KMeans(n_clusters=n_clusters, random_state=0)
    df['cluster'] = kmeans.fit_predict(coords)

    # Criação da pasta resultados (se não existir)
    resultados_dir = os.path.join(os.path.dirname(__file__), '..', 'resultados')
    os.makedirs(resultados_dir, exist_ok=True)

    # Gráfico
    plt.figure(figsize=(8,6))
    for i in range(n_clusters):
        cluster = df[df['cluster'] == i]
        plt.scatter(cluster['longitude'], cluster['latitude'], label=f'Cluster {i}')
    plt.xlabel("Longitude")
    plt.ylabel("Latitude")
    plt.title("Agrupamento de Entregas")
    plt.legend()

    # Caminho completo do arquivo a ser salvo
    caminho_imagem = os.path.join(resultados_dir, "clusters.png")
    plt.savefig(caminho_imagem)
    plt.close()  # Fecha o gráfico para não acumular

    return df
