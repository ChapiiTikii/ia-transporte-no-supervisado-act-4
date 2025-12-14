
# Actividad 4 – Métodos de aprendizaje no supervisado  
## Inteligencia Artificial

**Proyecto:** Transporte masivo  
**Enfoque:** Aprendizaje no supervisado (Clustering)


## Información académica

- **Estudiante:** Brandon Motta  
- **Programa:** Ingeniería en Ciencia de Datos  
- **Facultad:** Facultad de Ingeniería  
- **Universidad:** Fundación Universitaria Iberoamericana  
- **Asignatura:** Inteligencia Artificial  
- **Actividad:** Actividad 4 – Métodos de aprendizaje no supervisado  


## Descripción general del proyecto

Este repositorio corresponde a la **Actividad 4 del curso de Inteligencia Artificial**, cuyo objetivo es aplicar de manera práctica los **métodos de aprendizaje no supervisado** mediante el desarrollo de un modelo de clustering en Python.

El proyecto se desarrolla en el contexto de un **sistema de transporte masivo**, el mismo dominio abordado en actividades anteriores. Sin embargo, a diferencia de los enfoques simbólicos y supervisados trabajados previamente, en esta actividad se analiza el problema desde una perspectiva basada en datos **sin utilizar etiquetas o variables objetivo**, con el fin de descubrir patrones y agrupamientos entre los trayectos.

El modelo busca identificar **perfiles de viaje** a partir de características como distancia, número de estaciones, transbordos y condiciones de operación, permitiendo comprender el comportamiento general del sistema sin realizar predicciones explícitas.


## Objetivo del modelo

El objetivo principal del modelo es:

- Identificar agrupamientos de viajes con características similares.
- Analizar patrones de comportamiento dentro del sistema de transporte masivo.
- Aplicar técnicas de evaluación propias del aprendizaje no supervisado.
- Mantener un modelo interpretable y fácil de explicar.

Este tipo de análisis puede servir como apoyo para la comprensión del sistema y la exploración de escenarios, por ejemplo para segmentar trayectos o identificar grupos de viajes con condiciones similares.


## Flujo de trabajo implementado

El desarrollo del proyecto sigue el flujo propuesto en clase para problemas de aprendizaje automático no supervisado:

1. Identificación de los datos  
2. Definición del problema  
3. Preprocesamiento y escalamiento de variables  
4. Selección del algoritmo de clustering  
5. Evaluación del número de clusters  
6. Entrenamiento del modelo  
7. Análisis e interpretación de los resultados  


## Tecnologías utilizadas

- **Lenguaje:** Python  
- **Versión de Python:** **3.8.10** (requerida para compatibilidad con scikit-learn)  
- **Librerías principales:**
  - numpy
  - pandas
  - scikit-learn
  - matplotlib


## Estructura del repositorio

```

ia-transporte-no-supervisado/
│
├── src/
│   └── clustering_transporte.py
│
├── data/
│   └── raw/
│       └── dataset_transporte_no_supervisado.csv
│
├── outputs/
│   ├── codo_inercia.png
│   ├── silhouette.png
│   ├── resultados_clustering.json
│   └── promedios_por_cluster.csv
│
├── docs/
│   ├── descripcion_datos.md
│   └── pruebas_modelo.md
│
├── requirements.txt
├── README.md
└── .gitignore

````

## Cómo ejecutar el proyecto

### Instalar dependencias

Con el entorno virtual activo:

```bash
pip install -r requirements.txt
```


### Ejecutar el modelo

```bash
python src/clustering_transporte.py
```


## Resultados generados

Al ejecutar el script se generan automáticamente:

* Un dataset simulado:
  `data/raw/dataset_transporte_no_supervisado.csv`

* Gráficos para la selección del número de clusters:

  * `outputs/codo_inercia.png`
  * `outputs/silhouette.png`

* Archivos con los resultados del clustering:

  * `outputs/resultados_clustering.json`
  * `outputs/promedios_por_cluster.csv`

Estos resultados permiten analizar tanto el proceso de agrupamiento como las características promedio de cada cluster.


## Evaluación del modelo

Al tratarse de aprendizaje no supervisado, no se utilizan métricas de exactitud. En su lugar, se emplean:

* **Método del codo:** para analizar la inercia del modelo.
* **Silhouette score:** para evaluar la calidad de la separación entre clusters.

Las pruebas realizadas, junto con su análisis e interpretación, se encuentran documentadas en:

```
docs/pruebas_modelo.md
```


## Notas finales

El modelo desarrollado permite identificar patrones y perfiles de viaje dentro del sistema de transporte masivo sin utilizar etiquetas previas. Aunque los valores de las métricas son moderados, los resultados son coherentes con un conjunto de datos simulado y multidimensional.

El proyecto cumple con los objetivos formativos de la asignatura, evidenciando la correcta aplicación de los conceptos de aprendizaje no supervisado y su análisis crítico.
