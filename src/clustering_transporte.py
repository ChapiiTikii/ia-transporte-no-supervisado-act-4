"""
Actividad 4 - Metodos de aprendizaje no supervisado
Contexto: Transporte masivo

Objetivo:
- Agrupar viajes (registros) con caracteristicas similares usando tecnicas de clustering.
- No existe variable objetivo (no supervisado). Buscamos patrones o perfiles.

Tecnica principal:
- K-means (agrupamiento por centroides)

Evaluacion (no supervisado):
- Metodo del codo (inercia)
- Silhouette score (calidad de separacion de clusters)
"""

import os
import json
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import silhouette_score


def crear_dataset_simulado(n=400, seed=123):
    rng = np.random.default_rng(seed)

    dist_km = rng.uniform(2, 35, size=n).round(2)
    num_estaciones = (dist_km * rng.uniform(1.8, 3.2, size=n)).round().astype(int)
    num_transbordos = rng.integers(0, 3, size=n)

    hora_pico = rng.integers(0, 2, size=n)
    clima_lluvia = rng.integers(0, 2, size=n)
    incidente = rng.binomial(1, 0.12, size=n)
    dia_semana = rng.integers(0, 7, size=n)

    df = pd.DataFrame({
        "dist_km": dist_km,
        "num_estaciones": num_estaciones,
        "num_transbordos": num_transbordos,
        "hora_pico": hora_pico,
        "clima_lluvia": clima_lluvia,
        "incidente": incidente,
        "dia_semana": dia_semana
    })

    return df


def preprocesar(df):
    """
    En clustering suele ser importante escalar variables numericas para que
    ninguna domine el agrupamiento solo por su magnitud.

    - StandardScaler centra y escala (media 0, desviacion 1).
    """
    X = df.copy()
    scaler = StandardScaler()
    X_scaled = scaler.fit_transform(X)
    return X, X_scaled, scaler


def metodo_codo(X_scaled, k_min=2, k_max=10, seed=123):
    inertias = []
    ks = list(range(k_min, k_max + 1))

    for k in ks:
        model = KMeans(n_clusters=k, random_state=seed, n_init=10)
        model.fit(X_scaled)
        inertias.append(model.inertia_)

    return ks, inertias


def evaluar_silhouette(X_scaled, k_min=2, k_max=10, seed=123):
    scores = []
    ks = list(range(k_min, k_max + 1))

    for k in ks:
        model = KMeans(n_clusters=k, random_state=seed, n_init=10)
        labels = model.fit_predict(X_scaled)

        score = silhouette_score(X_scaled, labels)
        scores.append(score)

    return ks, scores


def entrenar_kmeans(X_scaled, k, seed=123):
    model = KMeans(n_clusters=k, random_state=seed, n_init=10)
    labels = model.fit_predict(X_scaled)
    return model, labels


def guardar_grafico_linea(x, y, titulo, xlabel, ylabel, filepath):
    plt.figure()
    plt.plot(x, y, marker="o")
    plt.title(titulo)
    plt.xlabel(xlabel)
    plt.ylabel(ylabel)
    plt.tight_layout()
    plt.savefig(filepath, dpi=150)
    plt.close()


def describir_clusters(df_original, labels):
    """
    Genera un resumen interpretable:
    - cantidad de registros por cluster
    - promedios por variable dentro de cada cluster

    Esto ayuda a explicar "que significa" cada grupo.
    """
    df = df_original.copy()
    df["cluster"] = labels

    conteo = df["cluster"].value_counts().sort_index()
    promedios = df.groupby("cluster").mean(numeric_only=True)

    return conteo, promedios


def main():
    os.makedirs("data/raw", exist_ok=True)
    os.makedirs("outputs", exist_ok=True)

    # 1) DATOS
    df = crear_dataset_simulado(n=400, seed=123)
    dataset_path = "data/raw/dataset_transporte_no_supervisado.csv"
    df.to_csv(dataset_path, index=False)

    # 2) PREPROCESAMIENTO (escala)
    X, X_scaled, scaler = preprocesar(df)

    # 3) SELECCION DE K (codo y silhouette)
    ks, inertias = metodo_codo(X_scaled, k_min=2, k_max=10, seed=123)
    guardar_grafico_linea(
        ks,
        inertias,
        "Metodo del codo (K-means)",
        "Numero de clusters (k)",
        "Inercia",
        "outputs/codo_inercia.png"
    )

    ks2, sil_scores = evaluar_silhouette(X_scaled, k_min=2, k_max=10, seed=123)
    guardar_grafico_linea(
        ks2,
        sil_scores,
        "Silhouette score (K-means)",
        "Numero de clusters (k)",
        "Silhouette",
        "outputs/silhouette.png"
    )

    # Elegimos k con base en silhouette (max) como criterio principal
    best_k = int(ks2[int(np.argmax(sil_scores))])

    # 4) ENTRENAR MODELO
    model, labels = entrenar_kmeans(X_scaled, k=best_k, seed=123)

    # 5) RESULTADOS Y DESCRIPCION
    conteo, promedios = describir_clusters(df, labels)

    # Guardar resultados
    resultados = {
        "k_elegido": best_k,
        "silhouette_scores": dict(zip([str(k) for k in ks2], [float(s) for s in sil_scores])),
        "inertias": dict(zip([str(k) for k in ks], [float(i) for i in inertias])),
        "tamano_clusters": {str(i): int(c) for i, c in conteo.items()}
    }

    with open("outputs/resultados_clustering.json", "w", encoding="utf-8") as f:
        json.dump(resultados, f, indent=2)

    promedios.to_csv("outputs/promedios_por_cluster.csv")

    # Consola (para video)
    print("Dataset:", dataset_path)
    print("Graficos: outputs/codo_inercia.png, outputs/silhouette.png")
    print("Resultados: outputs/resultados_clustering.json")
    print("Promedios por cluster: outputs/promedios_por_cluster.csv")
    print()
    print("k elegido:", best_k)
    print()
    print("Tamanos por cluster:")
    print(conteo)
    print()
    print("Promedios por cluster:")
    print(promedios)


if __name__ == "__main__":
    main()
