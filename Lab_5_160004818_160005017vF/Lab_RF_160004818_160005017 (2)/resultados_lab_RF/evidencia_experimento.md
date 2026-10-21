# Evidencia del experimento - Práctica 07 (Random Forests)

Fuente única para el reporte técnico (5.7). Todas las cifras del reporte deben citar una de estas tablas.

## Tabla A

| dato                     | valor            |
|:-------------------------|:-----------------|
| fecha                    | 2026-10-20 23:31 |
| python                   | 3.13.16          |
| numpy                    | 2.5.3            |
| pandas                   | 3.0.5            |
| scikit-learn             | 1.9.1            |
| matplotlib               | 3.11.2           |
| semilla                  | 42               |
| modo_ligero              | False            |
| n_jobs                   | 1                |
| nucleos                  | 2                |
| arboles                  | 300              |
| combinaciones_busqueda   | 20               |
| repeticiones_permutacion | 20               |
| repeticiones_cv_externa  | 2                |

## Tabla B

| dato                        | valor   |
|:----------------------------|:--------|
| casos                       | 569     |
| variables                   | 30      |
| prevalencia maligno (total) | 37.3%   |
| faltantes                   | 0       |
| filas duplicadas            | 0       |
| columnas constantes         | 0       |
| n entrenamiento             | 426     |
| n prueba                    | 143     |
| malignos entrenamiento      | 159     |
| malignos prueba             | 53      |

## Tabla C

| Modelo            | Accuracy      | Recall (maligno)   | F1            | ROC-AUC       | Accuracy entren.   | Tiempo (s)   |
|:------------------|:--------------|:-------------------|:--------------|:--------------|:-------------------|:-------------|
| Árbol de decisión | 0.916 ± 0.029 | 0.900 ± 0.046      | 0.889 ± 0.034 | 0.912 ± 0.027 | 1.000              | 0.12         |
| Random Forest     | 0.962 ± 0.019 | 0.937 ± 0.034      | 0.949 ± 0.026 | 0.988 ± 0.009 | 1.000              | 2.54         |

| modelo        | accuracy OOB   |
|:--------------|:---------------|
| Random Forest | 0.955          |

**Estabilidad (submuestras del 80%)**

| Modelo            | Accuracy media (80%)   | Rango       | Predicciones cambiadas   |
|:------------------|:-----------------------|:------------|:-------------------------|
| Árbol de decisión | 0.937 ± 0.008          | 0.923-0.951 | 6.9%                     |
| Random Forest     | 0.964 ± 0.009          | 0.944-0.979 | 1.3%                     |

## Tabla D

**Mejores hiperparámetros**

| hiperparámetro   | valor   |
|:-----------------|:--------|
| criterion        | entropy |
| max_depth        | nan     |
| max_features     | 0.5     |
| max_samples      | 0.5     |
| min_samples_leaf | 2       |

- mejor ROC-AUC en la CV interna: 0.988
- tiempo de la búsqueda: 45.5 s

**Base vs ajustado**

| RF                 | ROC-AUC       | Accuracy      | Recall (maligno)   |
|:-------------------|:--------------|:--------------|:-------------------|
| Base (por defecto) | 0.988 ± 0.011 | 0.955 ± 0.020 | 0.925 ± 0.042      |
| Ajustado           | 0.988 ± 0.007 | 0.955 ± 0.012 | 0.925 ± 0.025      |

**Curva de sensibilidad (max_depth, accuracy)**

| max_depth   | accuracy_entren   | accuracy_valid   |
|:------------|:------------------|:-----------------|
| 1.0         | 0.935             | 0.918            |
| 2.0         | 0.967             | 0.944            |
| 3.0         | 0.979             | 0.948            |
| 4.0         | 0.983             | 0.955            |
| 5.0         | 0.984             | 0.958            |
| 6.0         | 0.984             | 0.955            |
| 7.0         | 0.984             | 0.955            |
| 8.0         | 0.984             | 0.955            |
| 9.0         | 0.984             | 0.955            |
| 10.0        | 0.984             | 0.955            |
| 11.0        | 0.984             | 0.955            |
| 12.0        | 0.984             | 0.955            |
| 13.0        | 0.984             | 0.955            |
| 14.0        | 0.984             | 0.955            |
| 15.0        | 0.984             | 0.955            |
| 16.0        | 0.984             | 0.955            |
| 17.0        | 0.984             | 0.955            |
| 18.0        | 0.984             | 0.955            |
| 19.0        | 0.984             | 0.955            |
| 20.0        | 0.984             | 0.955            |

**Error OOB según el número de árboles**

| n_estimators   | accuracy OOB   |
|:---------------|:---------------|
| 25.0           | 0.962          |
| 50.0           | 0.962          |
| 100.0          | 0.958          |
| 200.0          | 0.955          |
| 300.0          | 0.955          |
| 400.0          | 0.955          |
| 500.0          | 0.955          |

**Efecto de cada hiperparámetro en la búsqueda (ROC-AUC medio de validación)**

| hiperparámetro   | valores probados   | ROC-AUC medio mínimo   | ROC-AUC medio máximo   | rango   |
|:-----------------|:-------------------|:-----------------------|:-----------------------|:--------|
| min_samples_leaf | 8                  | 0.9837                 | 0.9877                 | 0.0041  |
| max_depth        | 2                  | 0.9845                 | 0.9864                 | 0.0019  |
| max_features     | 4                  | 0.9851                 | 0.987                  | 0.0018  |
| criterion        | 2                  | 0.985                  | 0.9863                 | 0.0013  |
| max_samples      | 2                  | 0.9852                 | 0.9863                 | 0.0011  |

- rango de las 20 combinaciones: 0.9827 a 0.9882

## Tabla E

| Modelo              | Accuracy      | Recall        | F1            | ROC-AUC       | de (accuracy)   | Tiempo (s)   |
|:--------------------|:--------------|:--------------|:--------------|:--------------|:----------------|:-------------|
| Random Forest       | 0.954 ± 0.021 | 0.928 ± 0.035 | 0.938 ± 0.028 | 0.988 ± 0.008 | 0.021           | 7.95         |
| Árbol               | 0.925 ± 0.022 | 0.890 ± 0.044 | 0.899 ± 0.030 | 0.911 ± 0.028 | 0.022           | 0.64         |
| Logistic Regression | 0.969 ± 0.013 | 0.944 ± 0.034 | 0.958 ± 0.018 | 0.993 ± 0.007 | 0.013           | 0.94         |
| K-NN                | 0.962 ± 0.011 | 0.912 ± 0.027 | 0.948 ± 0.016 | 0.985 ± 0.008 | 0.011           | 0.9          |
| SVM                 | 0.968 ± 0.015 | 0.953 ± 0.029 | 0.958 ± 0.019 | 0.994 ± 0.004 | 0.015           | 0.82         |

**Métricas del RF ajustado en prueba**

| accuracy   | recall (maligno)   | f1    | roc_auc   |
|:-----------|:-------------------|:------|:----------|
| 0.972      | 0.925              | 0.961 | 0.995     |

- mal clasificados en prueba: 4 | FN: 4 | FP: 0

**Casos mal clasificados**

| caso   | real   | predicho   | prob_maligno   | tipo                 |
|:-------|:-------|:-----------|:---------------|:---------------------|
| 86     | 1      | 0          | 0.245          | FN (maligno perdido) |
| 193    | 1      | 0          | 0.437          | FN (maligno perdido) |
| 385    | 1      | 0          | 0.204          | FN (maligno perdido) |
| 73     | 1      | 0          | 0.116          | FN (maligno perdido) |

**Diferencias pliegue a pliegue (accuracy, 10 pliegues externos)**

| Comparación                         | Dif. media de accuracy   | de de la diferencia   | Pliegues donde RF gana   | Pliegues donde RF pierde   | Empates   |
|:------------------------------------|:-------------------------|:----------------------|:-------------------------|:---------------------------|:----------|
| Random Forest - Árbol               | +0.029                   | 0.024                 | 8 de 10                  | 1 de 10                    | 1         |
| Random Forest - Logistic Regression | -0.015                   | 0.023                 | 2 de 10                  | 5 de 10                    | 3         |
| Random Forest - K-NN                | -0.008                   | 0.022                 | 3 de 10                  | 5 de 10                    | 2         |
| Random Forest - SVM                 | -0.014                   | 0.027                 | 2 de 10                  | 7 de 10                    | 1         |

## Tabla F

**Top 10 por MDI con los demas rankings**

| variable             | MDI    | Perm. prueba (accuracy)   | Perm. prueba (ROC-AUC)   | Perm. entren. (accuracy)   | Perm. entren. (ROC-AUC)   |
|:---------------------|:-------|:--------------------------|:-------------------------|:---------------------------|:--------------------------|
| worst perimeter      | 0.2428 | 0.0157                    | 0.0105                   | 0.0021                     | 0.0025                    |
| worst radius         | 0.1533 | -0.0003                   | 0.0063                   | 0.0008                     | 0.0011                    |
| worst area           | 0.1328 | 0.0105                    | 0.0053                   | -0.0009                    | 0.0008                    |
| worst concave points | 0.1324 | 0.021                     | 0.0134                   | 0.0175                     | 0.0026                    |
| mean concave points  | 0.0954 | 0.0115                    | 0.0031                   | 0.0066                     | 0.0006                    |
| worst texture        | 0.0269 | 0.0164                    | 0.0009                   | 0.0099                     | 0.0012                    |
| mean texture         | 0.0223 | 0.0087                    | 0.0005                   | 0.0059                     | 0.0009                    |
| mean concavity       | 0.0215 | 0.007                     | -0.0002                  | 0.005                      | 0.0001                    |
| mean area            | 0.0195 | 0.0                       | -0.0                     | 0.0                        | 0.0                       |
| worst concavity      | 0.0159 | 0.0126                    | -0.0004                  | 0.0053                     | 0.0002                    |

**Spearman entre rankings**

|                          | MDI   | Perm. prueba (accuracy)   | Perm. prueba (ROC-AUC)   | Perm. entren. (accuracy)   | Perm. entren. (ROC-AUC)   |
|:-------------------------|:------|:--------------------------|:-------------------------|:---------------------------|:--------------------------|
| MDI                      | 1.0   | 0.636                     | 0.433                    | 0.254                      | 0.663                     |
| Perm. prueba (accuracy)  | 0.636 | 1.0                       | 0.16                     | 0.628                      | 0.596                     |
| Perm. prueba (ROC-AUC)   | 0.433 | 0.16                      | 1.0                      | 0.014                      | 0.495                     |
| Perm. entren. (accuracy) | 0.254 | 0.628                     | 0.014                    | 1.0                        | 0.457                     |
| Perm. entren. (ROC-AUC)  | 0.663 | 0.596                     | 0.495                    | 0.457                      | 1.0                       |

**Variables correlacionadas**

| umbral |rho|   | grupos   | variables retenidas   | accuracy prueba   | top permutación                                                              |
|:---------------|:---------|:----------------------|:------------------|:-----------------------------------------------------------------------------|
| 0.8            | 16       | 16                    | 0.972             | worst perimeter (0.190), worst concave points (0.062), worst texture (0.018) |
| 0.9            | 19       | 19                    | 0.986             | worst perimeter (0.152), worst concave points (0.056), worst texture (0.029) |

**Grupos con umbral 0.8**

| grupo    | variables                                                                                                       |
|:---------|:----------------------------------------------------------------------------------------------------------------|
| grupo 1  | smoothness error                                                                                                |
| grupo 2  | symmetry error                                                                                                  |
| grupo 3  | mean texture, worst texture                                                                                     |
| grupo 4  | texture error                                                                                                   |
| grupo 5  | mean compactness, mean concavity, mean concave points, worst compactness, worst concavity, worst concave points |
| grupo 6  | compactness error, concavity error                                                                              |
| grupo 7  | concave points error                                                                                            |
| grupo 8  | mean radius, mean perimeter, mean area, worst radius, worst perimeter, worst area                               |
| grupo 9  | radius error, perimeter error, area error                                                                       |
| grupo 10 | mean symmetry                                                                                                   |
| grupo 11 | worst symmetry                                                                                                  |
| grupo 12 | mean smoothness                                                                                                 |
| grupo 13 | worst smoothness                                                                                                |
| grupo 14 | mean fractal dimension                                                                                          |
| grupo 15 | worst fractal dimension                                                                                         |
| grupo 16 | fractal dimension error                                                                                         |

**Importancia por cardinalidad**

| grupo    | MDI    | Perm. prueba (accuracy)   |
|:---------|:-------|:--------------------------|
| ruido 2  | 0.0112 | 0.0004                    |
| ruido 20 | 0.0495 | 0.0054                    |
| ruido 4  | 0.0228 | 0.002                     |
| ruido ~n | 0.0718 | 0.0083                    |
| señal    | 0.2671 | 0.1739                    |

**Detalle por variable (sintético)**

| variable     | MDI    | Perm. prueba (accuracy)   | grupo    |
|:-------------|:-------|:--------------------------|:---------|
| senal_1      | 0.334  | 0.217                     | señal    |
| senal_2      | 0.2001 | 0.1307                    | señal    |
| ruido_2_0    | 0.0118 | -0.0012                   | ruido 2  |
| ruido_2_1    | 0.0111 | -0.0001                   | ruido 2  |
| ruido_2_2    | 0.0107 | 0.0024                    | ruido 2  |
| ruido_4_0    | 0.0226 | 0.0036                    | ruido 4  |
| ruido_4_1    | 0.0223 | -0.0013                   | ruido 4  |
| ruido_4_2    | 0.0236 | 0.0037                    | ruido 4  |
| ruido_20_0   | 0.0525 | 0.0045                    | ruido 20 |
| ruido_20_1   | 0.0488 | 0.0035                    | ruido 20 |
| ruido_20_2   | 0.0472 | 0.0081                    | ruido 20 |
| ruido_cont_0 | 0.0691 | 0.0033                    | ruido ~n |
| ruido_cont_1 | 0.0729 | 0.0111                    | ruido ~n |
| ruido_cont_2 | 0.0734 | 0.0106                    | ruido ~n |

**Variable duplicada**

| medida                  | sin copia   | con copia (suma del par)   |
|:------------------------|:------------|:---------------------------|
| MDI                     | 0.2428      | 0.4002                     |
| Perm. prueba (accuracy) | 0.0157      | -0.0007                    |

- accuracy en prueba con la copia: 0.958

## Tabla G

| Modelo               | Accuracy      | Recall        | F1            | ROC-AUC       | de (accuracy)   | Tiempo (s)   |
|:---------------------|:--------------|:--------------|:--------------|:--------------|:----------------|:-------------|
| ExtraTrees           | 0.960 ± 0.015 | 0.918 ± 0.035 | 0.945 ± 0.021 | 0.990 ± 0.007 | 0.015           | 2.77         |
| HistGradientBoosting | 0.966 ± 0.014 | 0.937 ± 0.025 | 0.954 ± 0.019 | 0.991 ± 0.005 | 0.014           | 1.49         |

**Brier score**

| modelo   | RF sin calibrar   | RF calibrado (sigmoid)   | RF calibrado (isotonic)   |
|:---------|:------------------|:-------------------------|:--------------------------|
| Brier    | 0.0302            | 0.0269                   | 0.0226                    |

## Tabla H

| titular                            | valor           |
|:-----------------------------------|:----------------|
| accuracy del RF ajustado en prueba | 0.972           |
| recall (maligno) en prueba         | 0.925           |
| f1 en prueba                       | 0.961           |
| ROC-AUC en prueba                  | 0.995           |
| accuracy OOB                       | 0.955           |
| variable top por MDI               | worst perimeter |
