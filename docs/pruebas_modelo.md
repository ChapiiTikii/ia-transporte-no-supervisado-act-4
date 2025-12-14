# Pruebas realizadas – Actividad 4  
## Métodos de aprendizaje no supervisado

Proyecto: Transporte masivo  
Modelo: Clustering con K-means


## Cómo ejecutar el proyecto

1. Crear y activar el entorno virtual.
2. Instalar las dependencias del proyecto:
```
pip install -r requirements.txt
```
3. Ejecutar el script principal:
```
python src/clustering_transporte.py
```


## Evidencia generada

Durante la ejecución del modelo se generan automáticamente los siguientes archivos:

- `data/raw/dataset_transporte_no_supervisado.csv`  
- `outputs/codo_inercia.png`  
- `outputs/silhouette.png`  
- `outputs/resultados_clustering.json`  
- `outputs/promedios_por_cluster.csv`  

Estos archivos permiten analizar el proceso de agrupamiento y los resultados obtenidos.


## Prueba 1 – Ejecución inicial del modelo no supervisado

### Configuración del experimento

- Tamaño del dataset: 400 registros
- Variables utilizadas:
  - dist_km
  - num_estaciones
  - num_transbordos
  - hora_pico
  - clima_lluvia
  - incidente
  - dia_semana
- Preprocesamiento: estandarización de variables mediante StandardScaler
- Algoritmo utilizado: K-means
- Rango evaluado de clusters: k = 2 a k = 10
- Semilla fija para garantizar reproducibilidad


### Criterios de evaluación

En aprendizaje no supervisado no se utilizan métricas de exactitud. En su lugar, se aplicaron los siguientes criterios:

- **Método del codo:** analiza la disminución de la inercia al aumentar el número de clusters, permitiendo identificar puntos donde la mejora deja de ser significativa.
- **Silhouette score:** mide el grado de separación entre los clusters, comparando la distancia interna con la distancia respecto a otros grupos.


### Resultados obtenidos

A partir del análisis del silhouette score, el mejor resultado se obtuvo con:

- **Número de clusters elegido (k): 10**
- **Silhouette score máximo aproximado: 0.22**

El método del codo mostró una reducción progresiva de la inercia sin un quiebre abrupto, lo que justifica complementar el análisis con la métrica de silhouette para la selección del valor de k.


### Distribución de los clusters

El tamaño de los clusters resultantes fue el siguiente:

- Cluster 0: 47 registros  
- Cluster 1: 37 registros  
- Cluster 2: 45 registros  
- Cluster 3: 34 registros  
- Cluster 4: 15 registros  
- Cluster 5: 48 registros  
- Cluster 6: 50 registros  
- Cluster 7: 23 registros  
- Cluster 8: 51 registros  
- Cluster 9: 50 registros  

La distribución es relativamente balanceada, sin clusters extremadamente pequeños, lo que indica un agrupamiento estable.


### Interpretación de los resultados

Los clusters obtenidos permiten identificar distintos perfiles de viaje dentro del sistema de transporte masivo, diferenciando trayectos según su distancia, número de estaciones, cantidad de transbordos y condiciones del entorno.

Aunque el valor del silhouette score es moderado, el resultado es coherente con un conjunto de datos simulado y multidimensional, donde los límites entre grupos no son completamente definidos. El modelo cumple con el objetivo del aprendizaje no supervisado al descubrir patrones sin utilizar etiquetas previas.