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


## Prueba 2 – Estabilidad del modelo ante cambio de semilla

### Objetivo
Evaluar la estabilidad del modelo de clustering al modificar la semilla aleatoria utilizada en el algoritmo K-means, manteniendo constantes el tamaño del dataset, las variables y el rango de clusters evaluado.


### Configuración del experimento
- Tamaño del dataset: 400 registros
- Algoritmo: K-means
- Rango de clusters evaluado: k = 2 a k = 10
- Preprocesamiento: estandarización de variables
- Cambio realizado: semilla aleatoria modificada de 123 a 999


### Resultados obtenidos
Tras ejecutar nuevamente el modelo con la nueva semilla, se obtuvieron los siguientes resultados:

- **Número de clusters elegido (k): 10**
- La distribución de los registros entre clusters presentó variaciones leves respecto a la prueba anterior.
- Los valores promedio de las variables por cluster también mostraron pequeñas diferencias.


### Interpretación
El hecho de que el valor óptimo de k se mantenga constante indica que el modelo presenta un comportamiento estable frente a cambios en la inicialización aleatoria de los centroides.

Las variaciones observadas en la composición interna de los clusters son esperables en algoritmos como K-means, ya que dependen del punto de partida del proceso de agrupamiento. Sin embargo, la estructura general del modelo se conserva, lo que sugiere que los patrones identificados no dependen de una configuración específica de la semilla.

Este resultado refuerza la robustez del modelo y confirma la coherencia del proceso de aprendizaje no supervisado aplicado al sistema de transporte masivo.

## Conclusiones de las pruebas realizadas

A partir de las pruebas realizadas sobre el modelo de aprendizaje no supervisado, se evidenció que el algoritmo de clustering K-means es capaz de identificar agrupamientos coherentes dentro del conjunto de datos del sistema de transporte masivo, aun cuando no se dispone de una variable objetivo.

La evaluación mediante el método del codo y el silhouette score permitió seleccionar un número de clusters adecuado, obteniendo resultados consistentes en las distintas ejecuciones del modelo. El hecho de que el valor óptimo de k se mantuviera estable al modificar la semilla aleatoria indica que el modelo presenta un comportamiento robusto y no depende de una inicialización específica.

Si bien los valores del silhouette score son moderados, estos resultados son esperables dado que el conjunto de datos es simulado y contiene múltiples variables que influyen de manera conjunta en el comportamiento de los trayectos. Aun así, los clusters obtenidos permiten identificar perfiles diferenciados de viaje, relacionados con la distancia, el número de estaciones, los transbordos y las condiciones de operación.

En conclusión, el modelo cumple con el objetivo del aprendizaje no supervisado al descubrir patrones relevantes en los datos sin utilizar etiquetas previas, y constituye una herramienta útil para el análisis exploratorio del sistema de transporte masivo.
