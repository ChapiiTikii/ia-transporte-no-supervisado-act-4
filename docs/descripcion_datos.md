# Descripción de los datos – Actividad 4  
## Métodos de aprendizaje no supervisado

### Contexto del proyecto

Los datos utilizados en esta actividad están relacionados con un sistema de transporte masivo, el mismo dominio trabajado en las actividades anteriores del curso de Inteligencia Artificial. En esta ocasión, el enfoque se centra en el uso de métodos de aprendizaje no supervisado para identificar patrones y agrupamientos entre los trayectos, sin utilizar una variable objetivo previamente definida.

El propósito del análisis es descubrir perfiles de viaje a partir de las características del sistema, tales como distancia, número de estaciones, transbordos y condiciones de operación, con el fin de comprender mejor el comportamiento general del transporte masivo.


### Origen de los datos

Debido a la ausencia de una fuente pública que contenga todas las variables necesarias para el desarrollo del ejercicio, se construyó un conjunto de datos **simulado** mediante Python. Este conjunto de datos busca representar de forma aproximada situaciones reales que pueden presentarse en un sistema de transporte masivo urbano.

Cada registro del dataset representa un viaje individual dentro del sistema.

El archivo se encuentra almacenado en la siguiente ruta del repositorio:

```
data/raw/dataset_transporte_no_supervisado.csv
```


### Variables del conjunto de datos

El conjunto de datos está compuesto por las siguientes variables:

- **dist_km:** distancia estimada del trayecto, medida en kilómetros.
- **num_estaciones:** número de estaciones recorridas durante el viaje.
- **num_transbordos:** cantidad de transbordos realizados entre líneas o rutas.
- **hora_pico:** variable binaria que indica si el viaje se realizó en hora pico (1) o fuera de ella (0).
- **clima_lluvia:** variable binaria que indica la presencia de lluvia durante el trayecto (1) o su ausencia (0).
- **incidente:** variable binaria que indica si ocurrió algún incidente durante el viaje (1) o no (0).
- **dia_semana:** día de la semana en que se realizó el viaje, representado con valores entre 0 y 6.


### Consideraciones para el aprendizaje no supervisado

En este conjunto de datos no se define una variable objetivo, ya que el objetivo del aprendizaje no supervisado es identificar patrones o agrupamientos a partir de las características disponibles, sin etiquetas previas.

Antes de aplicar el algoritmo de clustering, las variables fueron estandarizadas mediante un proceso de escalamiento, con el fin de evitar que aquellas con mayor magnitud influyeran de manera desproporcionada en el proceso de agrupamiento.