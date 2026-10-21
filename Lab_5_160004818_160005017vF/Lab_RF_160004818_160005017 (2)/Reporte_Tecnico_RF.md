## 1. Título

**Bosques aleatorios frente a un árbol individual, modelos de referencia y lectura crítica de la importancia de variables: un estudio sobre Breast Cancer Wisconsin (Diagnostic).**

Laboratorio de Computación Inteligente, Práctica 07. Autores: estudiantes 160004818 y 160005017. Universidad de los Llanos. Octubre de 2026.

## 2. Resumen

Este trabajo compara un árbol de decisión y un Random Forest de 300 árboles sobre el conjunto Breast Cancer Wisconsin (Diagnostic), revisa el efecto del ajuste de hiperparámetros, contrasta al bosque con cuatro clasificadores de referencia y audita sus rankings de importancia de características. La evaluación cuidó el conjunto de prueba: la partición estratificada 75/25 y las semillas quedaron fijas, la validación cruzada se hizo siempre dentro del entrenamiento y la prueba quedó para la evaluación final y los análisis descriptivos posteriores (errores, estabilidad, importancia y calibración del reto), nunca para elegir hiperparámetros. El bosque superó al árbol individual en validación cruzada (accuracy 0.962 ± 0.019 frente a 0.916 ± 0.029) y fue el único de los dos con estabilidad alta: 1.3% de predicciones cambiadas entre submuestras del 80% frente a 6.9% [Tabla C]. Frente a los modelos de referencia no se repitió la ventaja: Logistic Regression (0.969 ± 0.013), SVM (0.968 ± 0.015) y K-NN (0.962 ± 0.011) quedaron levemente por encima, y pliegue a pliegue el bosque ganó al árbol en 8 de 10 pliegues pero perdió frente a SVM en 7 de 10 [Tabla E]. El ajuste de 20 combinaciones no movió las medias (0.955 ± 0.012 del ajustado frente a 0.955 ± 0.020 del base) y costó 45.5 s [Tabla D]. En la prueba final el bosque ajustado logró 0.972 de accuracy con 4 falsos negativos, ningún falso positivo, y probabilidades por debajo del umbral en los cuatro casos [Tabla E]. En importancia de variables, MDI y permutación coinciden a medias (Spearman 0.636 en prueba) y los experimentos controlados reproducen los sesgos conocidos: el MDI se reparte entre variables duplicadas y crece con la cardinalidad del ruido, mientras la permutación castiga ambas cosas [Tabla F]. El conjunto de 30 variables se puede reducir a 19 conservando el desempeño (0.986 de accuracy de prueba) [Tabla F]. Concluimos que el ensamble estabiliza al árbol, que la comparación contra los baselines exige más evidencia y que ninguna medida de importancia autoriza una lectura causal.

## 3. Palabras clave

Random Forest; bagging; selección de características; importancia por impureza (MDI); importancia por permutación; validación cruzada anidada; calibración de probabilidades; Breast Cancer Wisconsin.

## 4. Introducción

Los bosques aleatorios son uno de los métodos de aprendizaje supervisado más usados sobre datos tabulares. La idea combina dos fuentes de aleatoriedad: el bagging de Breiman, que promedia árboles entrenados sobre submuestras bootstrap para reducir la varianza [Breiman1996], y la selección aleatoria de variables en cada división, que descorrelaciona los árboles y mejora el promedio [Breiman2001], con antecedentes en los bosques de decisión aleatorios de Ho [Ho1995]. La teoría de cada pieza está bien establecida [Hastie2009], pero su comportamiento práctico depende del conjunto: con muchas variables correlacionadas las medidas de importancia pueden contar historias distintas según cómo se calculen [Strobl2007] [Louppe2013], y el número de árboles tiene un punto de saturación a partir del cual agregar más ya no mejora el desempeño [Probst2018].

Este laboratorio aborda tres preguntas con un caso real de clasificación médica. Primero, cuánto agrega el ensamble frente a un árbol individual, mirando tanto el desempeño como la estabilidad de las predicciones. Segundo, si el ajuste de hiperparámetros produce mejoras que superen el ruido entre particiones o solo cambios menores. Tercero, qué dicen y qué no dicen las dos medidas de importancia más comunes (MDI y permutación) cuando se las somete a variables correlacionadas, ruido de distinta cardinalidad y copias casi idénticas de una misma señal. La última pregunta tiene un motivo metodológico explícito: importancia predictiva no es causalidad, y un ranking interno de un modelo no autoriza a leer relaciones de causa y efecto.

El documento se organiza así: la sección 5 describe los datos, la 6 el protocolo experimental, la 7 la configuración de los modelos y la 8 el esquema de ajuste y validación. Las secciones 9 a 11 presentan las métricas, los resultados y el análisis de importancia; la 12 discute, la 13 reúne limitaciones y amenazas a la validez, y la 14 cierra con conclusiones. Las citas corresponden solo a las referencias de la guía y toda cifra proviene de la evidencia del experimento (tablas A a H de `resultados_lab_RF/evidencia_experimento.md`).

## 5. Datos

**Observación.** Trabajamos con Breast Cancer Wisconsin (Diagnostic), el conjunto de características nucleares extraídas de imágenes de aspirado con aguja fina descrito por Street, Wolberg y Mangasarian [Street1993]. Son 569 tumores descritos por 30 variables numéricas continuas y una clase que recodificamos con 1 = maligno. La prevalencia de malignos es 37.3% [Tabla B]. La revisión de calidad no encuentra faltantes, filas duplicadas ni columnas constantes [Tabla B]. La partición estratificada que fija la semilla deja 426 casos de entrenamiento, con 159 malignos, y 143 de prueba, con 53 malignos [Tabla B]. Sobre las escalas, las medias de área y perímetro se cuentan en centenas y las de dimensión fractal en milésimas; la figura `eda_escalas.png` lo muestra en escala logarítmica. Sobre la correlación, varios pares superan una |rho| de 0.9 y el agrupamiento jerárquico por umbral 0.8 deja bloques como el que reúne radio, perímetro y área en sus versiones media y peor [Tabla F].

**Interpretación.** Las escalas dispares empujan una decisión de diseño: el escalamiento entra solo en los pipelines de Logistic Regression, K-NN y SVM, donde las distancias entre puntos importan; en árboles y bosques las particiones ortogonales no dependen de la escala. La colinealidad, por su parte, anticipa el problema de la actividad 5: radio, perímetro y área miden el mismo tamaño del tumor, así que compiten entre ellas por la misma señal y pueden repartirse la importancia.

## 6. Metodología

**Protocolo.** Fijamos la semilla 42 para la partición y para todos los componentes con azar; el entorno completo (versiones de las librerías, núcleos disponibles y modo de ejecución) queda registrado en [Tabla A]. La partición es 75/25 estratificada. La validación cruzada estratificada de 5 pliegues se usa dentro del entrenamiento para todo ajuste y comparación; el conjunto de prueba se reserva para la evaluación final del modelo elegido y los análisis descriptivos posteriores (errores, estabilidad, subconjuntos de variables y calibración del reto), y nunca participa en la elección de hiperparámetros. La comparación entre clasificadores usa validación cruzada anidada: externa repetida 5 × 2 con las mismas particiones para todos e interna de 3 pliegues para un ajuste pequeño de cada modelo [Tabla E]. El escalamiento, cuando corresponde, viaja dentro de un Pipeline para que se ajuste en cada pliegue. Los modelos se implementan con scikit-learn [Pedregosa2011]. El bosque se entrena con 300 árboles [Tabla A], tamaño que se verificó con el error OOB (sección 8).

**Convención de lectura.** Siguiendo la regla R3, las subsecciones rotuladas Observación describen cifras y hechos tal como salen de la evidencia; las rotuladas Interpretación las comentan. La separación se mantiene en las secciones 10 y 11. Ninguna cifra de este documento proviene de fuera de la evidencia generada por el notebook; lo que la evidencia no cubriera quedaría marcado como [DATO FALTANTE].

## 7. Configuración de RF y modelos de referencia

El Random Forest se entrenó con 300 árboles, `oob_score=True` y semilla 42 [Tabla A]. En la corrida final, el modelo ajustado quedó con `criterion` de entropía, `max_features` 0.5, `max_samples` 0.5 y `min_samples_leaf` 2, sin límite de profundidad [Tabla D]. El árbol individual crece sin poda y se usa como control del efecto del ensamble. Logistic Regression, K-NN y SVM llevan su escalamiento dentro de un Pipeline y un ajuste interno pequeño sobre rejillas de pocos valores, todos con semilla y particiones compartidas [Tabla E]. Los cuatro clasificadores de referencia y el bosque comparten las mismas particiones externas, de modo que las diferencias observadas no se explican por splits distintos [Tabla E].

## 8. Protocolo de ajuste y validación

El ajuste usó RandomizedSearchCV con el espacio de la Tabla 3 de la guía reproducido completo (max_features, max_depth, min_samples_leaf, max_samples y criterion), 20 combinaciones, 5 pliegues y `scoring="roc_auc"`, elegido por ser menos sensible al desbalance de clases que la accuracy [Tabla B]. En total son 100 ajustes de bosque; la búsqueda tardó 45.5 s [Tabla D]. Para estudiar la sensibilidad a un hiperparámetro movimos `max_depth` de 1 a 20 con el resto fijo en sus mejores valores, y graficamos entrenamiento contra validación (`sensibilidad_max_depth.png`) [Tabla D]. Como control adicional del tamaño del ensamble, el bosque reporta su accuracy fuera de la bolsa [Tabla C]. Para verificar que 300 árboles bastan, como pide la guía, se calculó el error OOB con 25 a 500 árboles y los hiperparámetros ajustados (`oob_vs_arboles.png`) [Tabla D]. Para comparar la influencia de cada hiperparámetro se resumió el ROC-AUC medio de validación de las 20 combinaciones agrupado por valor [Tabla D].

No aplicamos pruebas estadísticas formales. Todas las comparaciones entre modelos se leen contrastando la diferencia de medias contra la desviación entre pliegues, y lo repetimos cada vez para no sugerir una significación que no medimos (R7).

## 9. Métricas

- **Accuracy**: proporción de aciertos; con 37.3% de malignos [Tabla B] puede inflarse prediciendo la clase mayoritaria.
- **Recall de malignos**: fracción de malignos recuperados sobre el total de malignos; es la métrica natural de un escenario de cribado.
- **F1**: media armónica de precisión y recall; resume el compromiso entre los dos.
- **ROC-AUC**: capacidad de ordenar casos por probabilidad, independiente del umbral de decisión.
- **Accuracy OOB**: proporción de aciertos sobre los casos que cada árbol no vio en su bootstrap [Tabla C].
- **MDI e importancia por permutación**: dos medidas de importancia predictiva; la primera es interna al entrenamiento y la segunda rompe variables y mide la caída de la métrica [Tabla F].
- **Brier score**: error cuadrático medio de las probabilidades predichas; menor es mejor [Tabla G].

## 10. Resultados y visualizaciones

La evidencia completa vive en `resultados_lab_RF/evidencia_experimento.md` (tablas A a H); aquí se reporta lo esencial con la fuente de cada cifra. La tabla 1 resume la calidad del conjunto y la partición.

**Tabla 1. Calidad del conjunto y partición (escala: conteos absolutos; prevalencia en porcentaje).** Fuente: [Tabla B].

| Indicador | Valor |
|---|---|
| Casos | 569 |
| Variables | 30 |
| Prevalencia de malignos | 37.3% |
| Faltantes | 0 |
| Filas duplicadas | 0 |
| Columnas constantes | 0 |
| Entrenamiento | 426 |
| Prueba | 143 |

### 10.1 Actividad 2: árbol individual frente a Random Forest

**Objetivo y procedimiento.** Entrenar un árbol de decisión sin poda y un bosque de 300 árboles con OOB, compararlos con validación cruzada estratificada de 5 pliegues en el entrenamiento, examinar las matrices de confusión en la prueba y medir la estabilidad con 10 submuestras del 80% [Tabla C].

**Tabla 2. Árbol vs. Random Forest (media ± desviación entre pliegues; 5 pliegues estratificados sobre el entrenamiento; tiempo en segundos).** Fuente: [Tabla C].

| Modelo | Accuracy | Recall (maligno) | F1 | ROC-AUC | Accuracy entren. | Tiempo (s) |
|---|---|---|---|---|---|---|
| Árbol de decisión | 0.916 ± 0.029 | 0.900 ± 0.046 | 0.889 ± 0.034 | 0.912 ± 0.027 | 1.000 | 0.12 |
| Random Forest | 0.962 ± 0.019 | 0.937 ± 0.034 | 0.949 ± 0.026 | 0.988 ± 0.009 | 1.000 | 2.54 |

**Observación.** El bosque supera al árbol en las cuatro métricas de validación: accuracy 0.962 ± 0.019 frente a 0.916 ± 0.029, recall 0.937 ± 0.034 frente a 0.900 ± 0.046 y ROC-AUC 0.988 ± 0.009 frente a 0.912 ± 0.027 [Tabla C]. Los dos llegan a 1.000 de accuracy de entrenamiento [Tabla C]. La OOB del bosque es 0.955 [Tabla C]. Sobre las matrices de confusión en la prueba (`cm_arbol.png` y `cm_rf.png`), ambos aciertan 137 de 143 casos; el árbol reparte sus errores en 5 falsos negativos y 1 falso positivo, mientras el bosque comete 6 falsos negativos y ningún falso positivo [Tabla C]. En estabilidad, sobre submuestras del 80%, el bosque cambia 1.3% de las predicciones (rango 0.944-0.979) y el árbol 6.9% (rango 0.923-0.951) [Tabla C].

**Interpretación.** La fórmula de la varianza del promedio del ensamble, ρσ² + (1 − ρ)σ²/B, ordena el patrón: promediar árboles poco correlacionados encoge el término que depende de la correlación y con él la varianza del predictor. El árbol conserva toda su varianza y por eso oscila más entre submuestras [Breiman1996]. Los dos memorizan el entrenamiento (1.000), de modo que la ventaja del bosque no viene de ajustar mejor sino de promediar mejor. La OOB (0.955) cae dentro del intervalo de la validación cruzada (0.962 ± 0.019) y funciona como control barato del desempeño [Tabla C] [Breiman2001]. El tipo de error también difiere: el bosque concentra el error en falsos negativos, y en cáncer un falso negativo significa un diagnóstico postergado, mientras que un falso positivo cuesta exámenes adicionales y ansiedad. Ninguno de los dos tipos es gratis, pero no son el mismo costo clínico.

### 10.2 Actividad 3: ajuste de hiperparámetros

**Objetivo y procedimiento.** Ajustar el bosque con RandomizedSearchCV sobre el espacio de la Tabla 3 de la guía (20 combinaciones, 5 pliegues, scoring roc_auc), comparar base contra ajustado en la misma validación cruzada y construir la curva de sensibilidad de `max_depth` [Tabla D].

**Observación.** La búsqueda tardó 45.5 s y su mejor configuración quedó en 0.988 de ROC-AUC interno con `criterion` de entropía, `max_features` 0.5, `max_samples` 0.5, `min_samples_leaf` 2 y profundidad sin tope [Tabla D]. Base contra ajustado deja las medias empatadas: accuracy 0.955 ± 0.012 y 0.955 ± 0.020 respectivamente, ROC-AUC 0.988 en ambos [Tabla D]. La curva de sensibilidad muestra la validación en 0.918 con profundidad 1, un pico de 0.958 con profundidad 5 y un entrenamiento estancado en 0.984 desde profundidad 3 [Tabla D]. Las 20 combinaciones de la búsqueda quedan entre 0.9827 y 0.9882 de ROC-AUC medio de validación; agrupadas por valor, `min_samples_leaf` tiene el mayor rango (0.0041), seguido de `max_depth` (0.0019), `max_features` (0.0018), `criterion` (0.0013) y `max_samples` (0.0011) [Tabla D]. El error OOB es 0.962 con 25 árboles, 0.958 con 100 y 0.955 desde 200 hasta 500 [Tabla D]. Las figuras `sensibilidad_max_depth.png` y `oob_vs_arboles.png` lo dibujan.

**Interpretación.** La profundidad manda en el rango bajo, donde el modelo subentrena (en la búsqueda solo se probaron 5, 10 y sin tope, que ya están en la meseta); pasado el punto donde los árboles memorizan, la validación se aplana y el margen lo define la varianza que el promedio no elimina. El best_score_ de 0.988 es optimista porque es el máximo de 20 combinaciones evaluadas sobre las mismas 5 particiones [Tabla D]: quien gana una competencia interna siempre queda algo inflado por selección. Los rangos por hiperparámetro son indicativos y no medidas limpias de efecto, porque la búsqueda aleatoria no es factorial y cada valor se promedia sobre pocas combinaciones. Aun así, las 20 combinaciones caben en un rango de 0.0055, menor que la desviación del ROC-AUC del modelo ajustado (0.007) [Tabla D], y el OOB deja de cambiar desde 200 árboles, de modo que 300 bastan [Tabla D]. El ajuste, además, no compra una mejora medible de las medias; reduce la dispersión y documenta el proceso, pero no justifica por sí solo el costo.

### 10.3 Actividad 4: evaluación y comparación de desempeño

**Objetivo y procedimiento.** Comparar Random Forest con Árbol, Logistic Regression, K-NN y SVM mediante validación cruzada anidada (externa repetida 5 × 2, interna de 3 pliegues para ajuste pequeño de cada modelo), evaluar el bosque ajustado sobre la prueba y analizar sus errores [Tabla E].

**Tabla 4. Comparación de clasificadores (media y desviación entre pliegues; validación cruzada anidada 5 × 2; tiempo en segundos; "de (accuracy)" es la desviación estándar de la accuracy entre pliegues).** Fuente: [Tabla E].

| Modelo | Accuracy | Recall | F1 | ROC-AUC | de (accuracy) | Tiempo (s) |
|---|---|---|---|---|---|---|
| Random Forest | 0.954 ± 0.021 | 0.928 ± 0.035 | 0.938 ± 0.028 | 0.988 ± 0.008 | 0.021 | 7.95 |
| Árbol | 0.925 ± 0.022 | 0.890 ± 0.044 | 0.899 ± 0.030 | 0.911 ± 0.028 | 0.022 | 0.64 |
| Logistic Regression | 0.969 ± 0.013 | 0.944 ± 0.034 | 0.958 ± 0.018 | 0.993 ± 0.007 | 0.013 | 0.94 |
| K-NN | 0.962 ± 0.011 | 0.912 ± 0.027 | 0.948 ± 0.016 | 0.985 ± 0.008 | 0.011 | 0.90 |
| SVM | 0.968 ± 0.015 | 0.953 ± 0.029 | 0.958 ± 0.019 | 0.994 ± 0.004 | 0.015 | 0.82 |

**Observación.** El bosque queda cuarto de los cinco en accuracy (0.954 ± 0.021), detrás de Logistic Regression (0.969 ± 0.013), SVM (0.968 ± 0.015) y K-NN (0.962 ± 0.011), y delante solo del árbol (0.925 ± 0.022) [Tabla E]. Pliegue a pliegue, con las mismas 10 particiones externas, el bosque supera al árbol en 8 pliegues (diferencia media de accuracy +0.029, 1 pliegue en contra y 1 empate), mientras frente a Logistic Regression gana en 2, pierde en 5 y empata en 3 (-0.015), frente a SVM gana en 2, pierde en 7 y empata en 1 (-0.014) y frente a K-NN gana en 3, pierde en 5 y empata en 2 (-0.008) [Tabla E]. En recall de malignos queda segundo (0.928 ± 0.035), solo detrás de SVM (0.953 ± 0.029) [Tabla E]. La figura `comparacion_modelos.png` grafica las medias con sus desviaciones. En la prueba final el bosque ajustado logra 0.972 de accuracy, 0.925 de recall, 0.961 de F1 y 0.995 de ROC-AUC [Tabla E]. Los cuatro errores en prueba son falsos negativos; sus probabilidades de maligno fueron 0.245, 0.437, 0.204 y 0.116 para los casos 86, 193, 385 y 73 respectivamente [Tabla E]. En el reto opcional, ExtraTrees [Geurts2006] registra 0.960 ± 0.015 y HistGradientBoosting 0.966 ± 0.014 de accuracy bajo el mismo protocolo, con tiempos de 2.77 s y 1.49 s respectivamente [Tabla G] y las versiones del entorno en [Tabla A], y la calibración reduce el Brier de 0.0302 sin calibrar a 0.0269 con sigmoid y 0.0226 con isotonic [Tabla G].

**Interpretación.** Las diferencias medias frente a Logistic Regression, SVM y K-NN (de -0.008 a -0.015) son menores que la desviación de la diferencia entre pliegues (de 0.022 a 0.027) y el signo cambia de un pliegue a otro, así que no fueron consistentes [Tabla E]. Los 10 pliegues salen de 5 × 2 repeticiones y comparten casos, por lo que no son independientes y la comparación es descriptiva. Una comparación amplia de clasificadores sobre muchos conjuntos reporta a los bosques aleatorios y a las SVM entre los de mejor desempeño promedio [Fernandez2014], lo que es coherente con ver a la SVM cerca del bosque aquí. Una explicación posible, que este experimento no prueba, es que un conjunto pequeño de variables numéricas y casi lineales favorece a los modelos lineales. HistGradientBoosting queda apenas arriba del bosque en accuracy, de nuevo dentro del orden de una desviación [Tabla G]. La calibración sí muestra una mejora ordenada del Brier, porque las probabilidades de un bosque, aunque ordenen bien, no están pensadas como probabilidades calibradas. Y el sesgo de errores hacia falsos negativos matiza la lectura clínica del modelo.

### 10.4 Figuras del experimento

![Figura 1. Mapa de |correlación de Spearman| entre las 30 variables (escala de 0 a 1; más claro es más correlación).](resultados_lab_RF/eda_correlacion.png){width=55%}

![Figura 2. Cajas de cuatro variables en escala logarítmica, que muestra las escalas dispares.](resultados_lab_RF/eda_escalas.png){width=55%}

![Figura 3. Matriz de confusión del árbol en la prueba (143 casos; etiquetas benigno y maligno).](resultados_lab_RF/cm_arbol.png){width=35%}

![Figura 4. Matriz de confusión del Random Forest en la prueba (143 casos; etiquetas benigno y maligno).](resultados_lab_RF/cm_rf.png){width=35%}

![Figura 5. Accuracy de entrenamiento y de validación frente a `max_depth`, con el resto de hiperparámetros fijos en sus mejores valores.](resultados_lab_RF/sensibilidad_max_depth.png){width=65%}

![Figura 6. Accuracy OOB frente al número de árboles, con los hiperparámetros ajustados.](resultados_lab_RF/oob_vs_arboles.png){width=60%}

![Figura 7. Accuracy media de los cinco clasificadores en la validación cruzada anidada 5 × 2, con la desviación entre pliegues como barra de error (el eje vertical empieza en 0.88).](resultados_lab_RF/comparacion_modelos.png){width=65%}

![Figura 8. Accuracy en cada uno de los 10 pliegues externos de la validación anidada, una caja por clasificador (mismas particiones para todos).](resultados_lab_RF/comparacion_pliegues.png){width=65%}

![Figura 9. Top 15 variables por MDI (izquierda, calculado en entrenamiento) y permutación en prueba con accuracy de esas mismas variables, ordenadas por su propia importancia (derecha).](resultados_lab_RF/importancia_mdi_vs_perm.png){width=80%}

![Figura 10. Correlaciones de Spearman entre los cinco rankings de importancia.](resultados_lab_RF/spearman_importancias.png){width=50%}

![Figura 11. Importancia media por nivel de cardinalidad del ruido en el conjunto sintético, MDI y permutación en prueba con accuracy.](resultados_lab_RF/cardinalidad.png){width=60%}

![Figura 12. Diagrama de confiabilidad del bosque sin calibrar y calibrado con sigmoid e isotonic, con el Brier en la leyenda.](resultados_lab_RF/calibracion.png){width=50%}

## 11. Importancia de características

**Objetivo y procedimiento.** Obtener el ranking MDI del bosque ajustado y la importancia por permutación (20 repeticiones) en prueba con accuracy y ROC-AUC, y también en entrenamiento; comparar los rankings con Spearman; repetir el análisis agrupando variables correlacionadas por clustering jerárquico (umbrales 0.8 y 0.9) conservando una variable por grupo; y correr los dos experimentos controlados: cardinalidad del ruido en un conjunto sintético (`datos_cardinalidad`) y duplicado casi idéntico de la variable top [Tabla F].

**Observación.** El top por MDI lo encabezan las variables del peor contorno: `worst perimeter` (0.2428), `worst radius` (0.1533), `worst area` (0.1328) y `worst concave points` (0.1324), seguidas por `mean concave points` (0.0954) [Tabla F]. Con permutación en prueba y accuracy el orden cambia en la zona media: `worst concave points` lidera (0.021), `worst texture` queda segundo (0.0164), `worst perimeter` tercero (0.0157) y `worst radius` cae a -0.0003 [Tabla F]. La correlación de Spearman entre MDI y permutación en prueba con accuracy es 0.636; entre MDI y la permutación de entrenamiento baja a 0.254; y la permutación con ROC-AUC apenas se parece a la de accuracy (0.160) [Tabla F]. Al agrupar por |Spearman|, el conjunto queda en 16 variables con umbral 0.8 y 19 con umbral 0.9, y la accuracy de prueba no se cae: 0.972 y 0.986 respectivamente [Tabla F]. En el conjunto sintético con dos variables de señal, el MDI medio del ruido crece con su cardinalidad (0.0112 para el binario, 0.0228 para cuatro valores, 0.0495 para veinte y 0.0718 para el continuo), mientras la permutación en prueba los mantiene casi en cero (0.0004, 0.002, 0.0054 y 0.0083) y reserva los valores altos para la señal (0.1739 de permutación y 0.2671 de MDI) [Tabla F]. Al duplicar la variable top con una copia casi idéntica, el MDI del par suma 0.4002 frente a 0.2428 de la original sola, y la permutación del par se apaga a -0.0007 frente a 0.0157 [Tabla F]. La figura `importancia_mdi_vs_perm.png` compara los rankings y `spearman_importancias.png` resume las correlaciones.

**Interpretación.** El MDI reparte la importancia entre variables redundantes porque al elegir una división cualquiera del bloque, las otras quedan compitiendo por la misma señal; también premia a las variables con más puntos de corte posibles, y por eso el ruido de mayor cardinalidad se cuela en el ranking [Strobl2007] [Louppe2013]. La permutación, en cambio, mide el daño real al romper una variable dentro del modelo ajustado, pero cuando existe una copia o una variable muy correlacionada el modelo la reemplaza y la caída de la métrica se desvanece [Hooker2021]. Ninguna de las dos es "la verdad": la primera está sesgada por cardinalidad y correlación, y la segunda depende de la métrica, del conjunto donde se calcule y de cuánto extrapola al permutar valores imposibles. La lectura correcta es de conjunto: el tamaño y la forma del peor contorno son la señal central, la redundancia explica por qué 19 variables bastan, y ninguna de estas medidas autoriza una frase causal sobre el tumor.

## 12. Discusión

La pregunta de la actividad 5.6 sobre las condiciones en que el bosque gana tiene una respuesta doble. Frente al árbol individual la ventaja es clara y estable, con accuracy 0.962 ± 0.019 contra 0.916 ± 0.029 y una dispersión entre submuestras que se reduce de 6.9% a 1.3% de predicciones cambiadas [Tabla C]. Frente a los modelos de referencia no se replica: Logistic Regression, SVM y K-NN quedan levemente arriba en la validación anidada [Tabla E], con diferencias que caben dentro del orden de una desviación entre pliegues y con el signo cambiando de un pliegue a otro (el bosque pierde frente a SVM en 7 de 10) [Tabla E]. Este resultado es coherente con una literatura de benchmarks donde las SVM y los bosques están entre los mejores clasificadores en promedio [Fernandez2014], y con la idea de que, una vez que el número de árboles es suficiente, agregar más ya no mejora el desempeño [Probst2018], que aquí se observó en la curva del OOB [Tabla D].

En importancia de variables, el experimento deja tres lecciones concretas. Primero, MDI y permutación son medidas distintas y su acuerdo es parcial (Spearman 0.636 en prueba) [Tabla F]. Segundo, ambas tienen trampas sistemáticas: el MDI se infla con la cardinalidad y se reparte con la colinealidad, y la permutación se apaga cuando hay sustitutos casi perfectos, tal como predice la teoría [Strobl2007] [Hooker2021]. Tercero, agrupar por correlación y conservar una variable por grupo no degrada el desempeño (0.986 con 19 variables) [Tabla F], lo que sugiere que parte de la información está duplicada en bloques de variables, como radio, perímetro y área [Tabla F].

Sobre la causalidad, el mensaje es tajante: ambas medidas describen el modelo ajustado, no el mundo. Radio, perímetro y área crecen juntas porque describen el mismo tumor; una permutación rompe esa estructura de manera artificial y mide la respuesta del modelo, no la respuesta del fenómeno. Cualquier afirmación causal exigiría diseño experimental o intervención, no un ranking.

El reto opcional suma dos observaciones útiles: ExtraTrees y HistGradientBoosting quedan en el mismo orden de desempeño que el bosque, con diferencias dentro de una desviación [Tabla G], y la calibración isotonic mejora el Brier de 0.0302 a 0.0226 [Tabla G], recordatorio de que probabilidades útiles para decidir no salen gratis de un bosque recién entrenado.

## 13. Limitaciones y amenazas a la validez

- **Un solo conjunto real y pequeño.** 569 casos totales y 143 de prueba [Tabla B]; las conclusiones valen para este conjunto y no se extrapolan sin más datos a otras poblaciones o centros.
- **Pliegues no independientes.** Los 10 pliegues externos de la validación anidada 5 × 2 comparten casos, así que las diferencias pliegue a pliegue de [Tabla E] son descriptivas.
- **Sin prueba estadística formal.** Las comparaciones se leen contra la desviación entre pliegues (R7); declarar diferencias significativas requiere una prueba pareada por particiones que no ejecutamos.
- **Ajuste interno pequeño por diseño.** Las rejillas de la comparación anidada son cortas (3 pliegues, pocos valores) [Tabla E]; un ajuste más ambicioso podría mover el orden relativo de los clasificadores.
- **Uso múltiple del conjunto de prueba.** Además de la evaluación final, la prueba se usó para el análisis de errores, la estabilidad, los subconjuntos de variables y la calibración del reto [Tabla E] [Tabla F]; eso es adecuado para diagnóstico descriptivo, pero contamina esas cifras para cualquier afirmación confirmatoria sobre los mismos datos.
- **Ruido en las medidas de importancia.** La permutación depende de la métrica, del conjunto y de las 20 repeticiones; diferencias de pocas milésimas no deberían sobreinterpretarse [Tabla F].
- **Umbral fijo en 0.5.** Accuracy y recall dependen del corte elegido para convertir probabilidades en decisiones; el ROC-AUC mitiga parcialmente el problema, pero el costo clínico relativo de los dos tipos de error es una decisión aparte que este experimento no optimiza.
- **Origen histórico de los datos.** El conjunto viene de una única institución y de la década de 1990 [Street1993]; es un banco de pruebas estándar, no una muestra representativa de la práctica clínica actual.

## 14. Conclusiones

1. Sobre las mismas particiones, el bosque estabiliza las predicciones del árbol y mejora todas las métricas (accuracy 0.962 ± 0.019 frente a 0.916 ± 0.029; 1.3% de predicciones cambiadas frente a 6.9%) [Tabla C].
2. Frente a los clasificadores de referencia, Random Forest no logró una ventaja consistente: quedó en 0.954 ± 0.021 de accuracy con Logistic Regression (0.969 ± 0.013), SVM (0.968 ± 0.015) y K-NN (0.962 ± 0.011) arriba, y pliegue a pliegue perdió frente a SVM en 7 de 10 pliegues [Tabla E]. La comparación exige más datos y una prueba pareada por particiones.
3. El ajuste de hiperparámetros no movió las medias (0.955 ± 0.012 frente a 0.955 ± 0.020), solo redujo la dispersión, con un costo de 45.5 s [Tabla D].
4. El modelo elegido, evaluado una sola vez en la prueba, alcanzó 0.972 de accuracy con 4 falsos negativos y ningún falso positivo; el caso más ambiguo quedó a un paso del umbral con 0.437 de probabilidad [Tabla E].
5. La importancia predictiva se concentra en tamaño y forma del peor contorno, con acuerdo parcial entre MDI y permutación (Spearman 0.636) [Tabla F]; en este conjunto, conservar una variable por grupo de correlación mantiene la accuracy de prueba con 19 variables (0.986) [Tabla F].
6. La calibración isotonic mejora las probabilidades (Brier 0.0226 frente a 0.0302 sin calibrar) [Tabla G], sin cambiar el ordenamiento por AUC.
7. Ninguna medida de importancia es causal; el paso siguiente natural es validación cruzada repetida con prueba pareada, más conjuntos y análisis de subgrupos clínicamente definidos.

## 15. Referencias

[Alpaydin2010] Alpaydın, E. (2010). Introduction to machine learning (2nd ed.). MIT Press. Cap. 9 (Decision Trees) y cap. 17 (Combining Multiple Learners).

[Breiman1996] Breiman, L. (1996). Bagging predictors. Machine Learning, 24(2), 123-140. https://doi.org/10.1007/BF00058655

[Breiman2001] Breiman, L. (2001). Random forests. Machine Learning, 45(1), 5-32. https://doi.org/10.1023/A:1010933404324

[Fernandez2014] Fernández-Delgado, M., Cernadas, E., Barro, S., & Amorim, D. (2014). Do we need hundreds of classifiers to solve real world classification problems? Journal of Machine Learning Research, 15, 3133-3181.

[Geurts2006] Geurts, P., Ernst, D., & Wehenkel, L. (2006). Extremely randomized trees. Machine Learning, 63(1), 3-42. https://doi.org/10.1007/s10994-006-6226-1

[Hastie2009] Hastie, T., Tibshirani, R., & Friedman, J. (2009). The elements of statistical learning (2nd ed.), cap. 15. Springer.

[Ho1995] Ho, T. K. (1995). Random decision forests. En Proceedings of the 3rd International Conference on Document Analysis and Recognition (Vol. 1, pp. 278-282). IEEE. https://doi.org/10.1109/ICDAR.1995.598994

[Hooker2021] Hooker, G., Mentch, L., & Zhou, S. (2021). Unrestricted permutation forces extrapolation: Variable importance requires at least one more model, or there is no free variable importance. Statistics and Computing, 31, 82. https://doi.org/10.1007/s11222-021-10057-z

[Louppe2013] Louppe, G., Wehenkel, L., Sutera, A., & Geurts, P. (2013). Understanding variable importances in forests of randomized trees. En Advances in Neural Information Processing Systems 26.

[Pedregosa2011] Pedregosa, F., et al. (2011). Scikit-learn: Machine learning in Python. Journal of Machine Learning Research, 12, 2825-2830.

[Probst2018] Probst, P., & Boulesteix, A.-L. (2018). To tune or not to tune the number of trees in random forest. Journal of Machine Learning Research, 18(181), 1-18.

[Strobl2007] Strobl, C., Boulesteix, A.-L., Zeileis, A., & Hothorn, T. (2007). Bias in random forest variable importance measures: Illustrations, sources and a solution. BMC Bioinformatics, 8, 25. https://doi.org/10.1186/1471-2105-8-25

[Street1993] Street, W. N., Wolberg, W. H., & Mangasarian, O. L. (1993). Nuclear feature extraction for breast tumor diagnosis. Proc. SPIE 1905, 861-870.

[sklearn-doc] scikit-learn developers. RandomForestClassifier; Permutation feature importance; Cross-validation; Tuning the hyper-parameters of an estimator. https://scikit-learn.org/stable/

## 5.7.3 Registro de mejora iterativa del prompt

La versión inicial partió del archivo `prompt_reporte_tecnico.md` y cada iteración corrigió un problema concreto detectado al auditar el borrador. Las tres versiones fueron:

| Versión | Cambio introducido | Efecto en el texto generado |
|---|---|---|
| Versión 1 (inicial) | Prompt base: rol de coautor técnico, fuente única de evidencia, secciones obligatorias y reglas R1-R12 resumidas. | Borrador completo pero con dos defectos: frases de superioridad sin respaldo ("el bosque superó claramente a los modelos de referencia") y cifras sin etiqueta de tabla. |
| Versión 2 | Se exigió citar [Tabla X] junto a cada cifra y reformular las afirmaciones de superioridad o causales según R6 y R7: contrastar siempre las medias contra la desviación entre pliegues y prohibir el léxico causal. | Desaparecieron las afirmaciones absolutas: la comparación con Logistic Regression y SVM quedó descrita como diferencia dentro del orden de una desviación entre pliegues, y las frases sobre importancia se restringieron al modelo ajustado. |
| Versión 3 | Se pidió separar MDI y permutación en toda la sección de importancia (R5), aplicar la lista anti-IA completa (sin rayas largas, sin muletillas, vocabulario concreto) y hacer una autoevaluación previa contra R1-R12. | La sección de importancia pasó a explicar sesgo de cardinalidad y colinealidad con los experimentos controlados como evidencia; el texto quedó con cierres específicos, sin vocabulario inflado y con cada cifra etiquetada. |

## 5.7.4 Verificación crítica (Tabla 5)

**Tabla 5. Verificación crítica del borrador (todas las cifras cuantitativas, las referencias y las interpretaciones).** Tipo: cuantitativa / interpretativa / referencia. Estado: correcta / corregida / eliminada.

| # | Afirmación (cita textual) | Fuente en la evidencia | Tipo | Estado | Corrección |
|---|---|---|---|---|---|
| 1 | "569 tumores ... 30 variables ... prevalencia de malignos 37.3%" | [Tabla B] | cuantitativa | correcta | Ninguna |
| 2 | "426 de entrenamiento (159 malignos) y 143 de prueba (53 malignos)" | [Tabla B] | cuantitativa | correcta | Ninguna |
| 3 | "árbol: accuracy 0.916 ± 0.029 ... recall 0.900 ± 0.046" | [Tabla C] | cuantitativa | correcta | Ninguna |
| 4 | "bosque: accuracy 0.962 ± 0.019 ... ROC-AUC 0.988 ± 0.009" | [Tabla C] | cuantitativa | correcta | Ninguna |
| 5 | "accuracy OOB del bosque: 0.955" | [Tabla C] | cuantitativa | correcta | Ninguna |
| 6 | "estabilidad: 1.3% de predicciones cambiadas (rango 0.944-0.979) frente a 6.9% (rango 0.923-0.951)" | [Tabla C] | cuantitativa | correcta | Ninguna |
| 7 | "búsqueda: 45.5 s; mejores valores entropy, 0.5, 0.5, 2" | [Tabla D] | cuantitativa | correcta | Se aclara que `max_depth` quedó sin tope (registrado como nan) |
| 8 | "best_score_ interno de 0.988" | [Tabla D] | cuantitativa | correcta | Ninguna |
| 9 | "base 0.955 ± 0.020 contra ajustado 0.955 ± 0.012 de accuracy" | [Tabla D] | cuantitativa | correcta | Ninguna |
| 10 | "curva de sensibilidad: 0.918 con profundidad 1, pico 0.958 con 5, entrenamiento 0.984" | [Tabla D] | cuantitativa | correcta | Ninguna |
| 11 | "Tabla 4: los cinco clasificadores con sus medias y desviaciones (0.954, 0.925, 0.969, 0.962, 0.968 en accuracy)" | [Tabla E] | cuantitativa | correcta | Ninguna |
| 12 | "prueba del bosque ajustado: 0.972, 0.925, 0.961 y 0.995" | [Tabla E] | cuantitativa | correcta | Ninguna |
| 13 | "4 falsos negativos con probabilidades 0.245, 0.437, 0.204 y 0.116" | [Tabla E] | cuantitativa | correcta | Ninguna |
| 14 | "MDI: 0.2428, 0.1533, 0.1328, 0.1324, 0.0954" | [Tabla F] | cuantitativa | correcta | Ninguna |
| 15 | "Spearman MDI-permutación: 0.636 en prueba, 0.254 en entrenamiento, 0.160 entre métricas" | [Tabla F] | cuantitativa | correcta | Ninguna |
| 16 | "reducción por correlación: 16 y 19 variables con accuracy de prueba 0.972 y 0.986" | [Tabla F] | cuantitativa | correcta | Ninguna |
| 17 | "cardinalidad del ruido: MDI 0.0112, 0.0228, 0.0495, 0.0718; permutación 0.0004, 0.002, 0.0054, 0.0083; señal 0.2671 y 0.1739" | [Tabla F] | cuantitativa | correcta | Ninguna |
| 18 | "duplicado: MDI del par 0.4002; permutación del par -0.0007" | [Tabla F] | cuantitativa | correcta | Ninguna |
| 19 | "reto: ExtraTrees 0.960 ± 0.015 y HistGradientBoosting 0.966 ± 0.014; Brier 0.0302, 0.0269 y 0.0226" | [Tabla G] | cuantitativa | correcta | Ninguna |
| 20 | "entorno: semilla 42, 300 árboles, 20 combinaciones, 20 repeticiones, n_jobs 1, 2 núcleos" | [Tabla A] | cuantitativa | correcta | Ninguna |
| 21 | Las 14 referencias del reporte (Alpaydin a sklearn-doc) | Bibliografía de la guía | referencia | correcta | Verificadas una a una contra la lista de la guía; ninguna cita queda fuera de ella |
| 22 | "La brecha árbol-bosque no parece ruido de partición" | [Tabla C] | interpretativa | corregida | Se matizó: sin prueba formal no se declara superioridad estadística |
| 23 | "best_score_ es optimista por selección sobre las mismas particiones" | [Tabla D] | interpretativa | correcta | Ninguna |
| 24 | "HistGradientBoosting queda levemente arriba del bosque" | [Tabla G] | interpretativa | corregida | Se aclara que la diferencia queda dentro de una desviación entre pliegues |
| 25 | "La calibración isotonic corrige mejor las probabilidades que sigmoid" | [Tabla G] | interpretativa | correcta | Ninguna |
| 26 | "El MDI se reparte entre variables duplicadas en lugar de duplicarse" | [Tabla F] | interpretativa | correcta | Se precisó que la suma del par (0.4002) no llega al doble de 0.2428 |
| 27 | "La permutación castiga el ruido de cardinalidad alta" | [Tabla F] | interpretativa | correcta | Ninguna |
| 28 | "El ensamble permite reducir de 30 a 19 variables sin perder desempeño" | [Tabla F] | interpretativa | correcta | Se limita la afirmación a este conjunto y este modelo |
| 29 | "Ninguna medida de importancia es causal" | [Tabla F] | interpretativa | correcta | Ninguna |
| 30 | "El bosque concentra el error en falsos negativos y evita falsos positivos" | [Tabla E] | interpretativa | correcta | Se restringe a la prueba de 143 casos |
| 31 | "El ajuste no compra una mejora medible de las medias" | [Tabla D] | interpretativa | corregida | Se matizó: reduce la dispersión (0.020 a 0.012) pero no la media; no se afirma que el ajuste carezca de valor |
| 32 | "pliegue a pliegue el bosque gana al árbol en 8 de 10 pliegues, pierde frente a SVM en 7 de 10 y frente a Logistic Regression en 5 de 10" | [Tabla E] | cuantitativa | correcta | Ninguna |
| 33 | "error OOB: 0.962 con 25 árboles, 0.958 con 100 y 0.955 desde 200 hasta 500" | [Tabla D] | cuantitativa | correcta | Ninguna |
| 34 | "las 20 combinaciones quedan entre 0.9827 y 0.9882; min_samples_leaf tiene el mayor rango (0.0041)" | [Tabla D] | cuantitativa | correcta | Se aclara que los rangos son indicativos por la búsqueda no factorial |
| 35 | "`worst perimeter` queda segundo en permutación en prueba (0.0157)" | [Tabla F] | cuantitativa | corregida | Es tercero; el segundo es `worst texture` (0.0164) |
| 36 | "los benchmarks encuentran que Logistic Regression y SVM son duros de batir en conjuntos pequeños [Fernandez2014]" | Guía (referencia) | referencia | corregida | La referencia reporta a los bosques y a las SVM entre los mejores en promedio; no se le atribuye lo de Logistic Regression |
| 37 | "el ajuste fino de hiperparámetros no siempre paga su costo [Probst2018]" | Guía (referencia) | referencia | corregida | Probst2018 trata del número de árboles; se reformuló para ese tema y se retiró la cita de otras frases |
| 38 | "la mitad de la información está duplicada en bloques de tamaño y forma" | [Tabla F] | interpretativa | corregida | Pasar de 30 a 19 variables no equivale a la mitad; se reformuló como "parte de la información" |
| 39 | "Ninguna medida de importancia es causal [Hooker2021]" | Guía (referencia) | referencia | corregida | Hooker2021 trata de la extrapolación de la permutación, no de causalidad; se retiró la cita de esa frase |

## Declaración de uso de IA

Herramienta: Claude (Anthropic). Fecha de uso: domingo 18 de octubre de 2026. Los autores declaramos que usamos este asistente de IA generativa para estructurar el borrador de este reporte a partir de `resultados_lab_RF/evidencia_experimento.md`, para aplicar la revisión de estilo y para escribir los scripts de auditoría que revisan cifras, frases y referencias. El diseño experimental, la ejecución del notebook y la verificación final fueron nuestros: revisamos una por una que cada cifra del reporte aparezca en las tablas A a H de la evidencia, que las citas se limiten a las catorce referencias de la guía y que las interpretaciones se distingan de las observaciones. Las tres iteraciones del prompt quedaron registradas en 5.7.3 y la verificación crítica completa en la Tabla 5. No se inventaron datos, referencias ni mediciones.
