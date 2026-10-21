# Prompt del reporte técnico · Práctica 07 (Random Forests)

Autores: estudiantes 160004818 y 160005017. Universidad de los Llanos, octubre de 2026.

Este archivo parte de la plantilla `prompt_reporte_tecnico.md` del curso. Contiene las tres versiones del prompt que se usaron. El registro de cambios y efectos está en la sección 5.7.3 del reporte, y la verificación del borrador en la Tabla 5.

En las tres versiones se pegó al final `resultados_lab_RF/evidencia_experimento.md`, generado por `Lab_Random_Forest.ipynb`, junto con las respuestas (A) del notebook.

---

## Versión 1 (plantilla del curso, completada)

```text
ROL
Actúa como coautor técnico de un reporte de Machine Learning con estilo de artículo científico corto, en español
académico claro, preciso y objetivo (términos técnicos en inglés entre paréntesis la primera vez).

CONTEXTO
Somos estudiantes de Ingeniería de Sistemas (Computación Inteligente, Universidad de los Llanos). Evaluamos un
Random Forest (RandomForestClassifier de scikit-learn) en Breast Cancer Wisconsin (Diagnostic) (clase positiva =
maligno), lo comparamos con un árbol de decisión, Logistic Regression, K-NN y SVM, ajustamos hiperparámetros con
validación cruzada y analizamos la importancia de características por MDI y por permutación, incluyendo dos
experimentos sintéticos (cardinalidad y copia correlacionada). Autores: estudiantes 160004818 y 160005017.
Fecha: octubre de 2026.

EVIDENCIA (ÚNICA FUENTE PERMITIDA)
Al final está "evidencia_experimento.md" (configuración, entorno, hiperparámetros y tablas A–H) y nuestras
respuestas de análisis. Figuras disponibles: eda_correlacion.png, eda_escalas.png, cm_arbol.png, cm_rf.png,
sensibilidad_max_depth.png, oob_vs_arboles.png, comparacion_modelos.png, comparacion_pliegues.png,
importancia_mdi_vs_perm.png, spearman_importancias.png, cardinalidad.png, calibracion.png.

TAREA
Redacta un borrador con EXACTAMENTE estas secciones:
1. Título  2. Resumen (máx. 200 palabras)  3. Palabras clave (4–6)  4. Introducción
5. Descripción del conjunto de datos  6. Metodología y diseño experimental
7. Configuración de Random Forest y de los modelos de referencia  8. Protocolo de ajuste y validación
9. Métricas de desempeño  10. Resultados y visualizaciones  11. Análisis de importancia de características
12. Discusión  13. Limitaciones y amenazas a la validez  14. Conclusiones  15. Referencias verificables

REGLAS OBLIGATORIAS
R1. Usa EXCLUSIVAMENTE los números de la evidencia, con los mismos decimales. No inventes métricas,
    experimentos, conjuntos de datos, hiperparámetros, figuras ni tablas.
R2. Indica la fuente de cada número entre corchetes, p. ej. [Tabla D] o [configuración].
R3. Separa OBSERVACIONES (lo medido) de INTERPRETACIONES ("esto sugiere", "una posible explicación es").
R4. Describe los hiperparámetros (número de árboles, max_features, max_depth, min_samples_leaf, etc.), la
    partición, la validación cruzada, la semilla, la métrica de selección y el uso único del conjunto de prueba.
R5. Explica la diferencia entre MDI (disminución de impureza, calculada en entrenamiento, sesgada hacia variables
    con muchos valores) y la importancia por permutación (caída de la métrica en el conjunto de prueba, depende de
    la métrica y se diluye con variables correlacionadas). Indica conjunto, métrica y repeticiones.
R6. No interpretes la importancia como causalidad. Una importancia alta no implica causa; una baja no implica que la
    variable sea inútil (puede tener sustitutos correlacionados).
R7. No afirmes superioridad ni significancia estadística: la evidencia no incluye pruebas estadísticas. Compara las
    diferencias con la desviación entre pliegues y dilo explícitamente. El valor "ajustado" de la Tabla D es optimista.
R8. Incluye limitaciones: un solo conjunto real, tamaño de muestra, espacios de búsqueda pequeños, una sola partición
    de prueba, variables correlacionadas, entorno de cómputo, ausencia de pruebas estadísticas.
R9. Si falta un dato, escribe [DATO FALTANTE: ...]; si una conclusión no puede justificarse, [NO JUSTIFICABLE: ...].
R10. Tablas y figuras con título numerado, métrica y escala (proporción en [0, 1]) y leyenda; refiérelas en el texto.
     Para figuras, escribe sólo el pie y el nombre del archivo.
R11. Mantén consistencia: cada afirmación de Discusión y Conclusiones debe apoyarse en un resultado de las
     secciones 10 u 11.
R12. Usa ÚNICAMENTE estas referencias; si crees que falta una, escribe [REFERENCIA SUGERIDA – VERIFICAR] sin
     inventar autores, años ni DOI:
     - Alpaydın, E. (2010). Introduction to machine learning (2nd ed.). MIT Press. Caps. 9 y 17.
     - Breiman, L. (1996). Bagging predictors. Machine Learning, 24(2), 123–140. https://doi.org/10.1007/BF00058655
     - Breiman, L. (2001). Random forests. Machine Learning, 45(1), 5–32. https://doi.org/10.1023/A:1010933404324
     - Fernández-Delgado, M., Cernadas, E., Barro, S., & Amorim, D. (2014). Do we need hundreds of classifiers to
       solve real world classification problems? JMLR, 15, 3133–3181.
     - Geurts, P., Ernst, D., & Wehenkel, L. (2006). Extremely randomized trees. Machine Learning, 63(1), 3–42.
       https://doi.org/10.1007/s10994-006-6226-1
     - Hastie, T., Tibshirani, R., & Friedman, J. (2009). The elements of statistical learning (2nd ed.), cap. 15.
       Springer.
     - Ho, T. K. (1995). Random decision forests. Proceedings of the 3rd ICDAR, 1, 278–282.
       https://doi.org/10.1109/ICDAR.1995.598994
     - Hooker, G., Mentch, L., & Zhou, S. (2021). Unrestricted permutation forces extrapolation. Statistics and
       Computing, 31, 82. https://doi.org/10.1007/s11222-021-10057-z
     - Louppe, G., Wehenkel, L., Sutera, A., & Geurts, P. (2013). Understanding variable importances in forests of
       randomized trees. NeurIPS 26.
     - Pedregosa, F., et al. (2011). Scikit-learn: Machine learning in Python. JMLR, 12, 2825–2830.
     - Probst, P., & Boulesteix, A.-L. (2018). To tune or not to tune the number of trees in random forest.
       JMLR, 18(181), 1–18.
     - Strobl, C., Boulesteix, A.-L., Zeileis, A., & Hothorn, T. (2007). Bias in random forest variable importance
       measures. BMC Bioinformatics, 8, 25. https://doi.org/10.1186/1471-2105-8-25
     - Street, W. N., Wolberg, W. H., & Mangasarian, O. L. (1993). Nuclear feature extraction for breast tumor
       diagnosis. Proc. SPIE 1905, 861–870.
     - scikit-learn developers. RandomForestClassifier; Permutation feature importance; Cross-validation.
       https://scikit-learn.org/stable/

FORMATO DE SALIDA
Markdown con encabezados numerados. Al final agrega "Lista de verificación para los autores" con: (a) cada
afirmación cuantitativa y su fuente; (b) todos los [DATO FALTANTE] y [NO JUSTIFICABLE]; (c) las frases
interpretativas que los autores deben revisar.

[evidencia_experimento.md y respuestas (A)]
```

Cambios frente a la plantilla: se completaron autores, fecha, figuras y la lista de referencias con las 14 de la bibliografía de la guía. En R7 se cambió "Tabla C" por "Tabla D", que es donde nuestra evidencia guarda el resultado del ajuste.

---

## Versión 2

Se mantiene la versión 1 completa y se agrega este bloque después de REGLAS OBLIGATORIAS.

```text
CORRECCIONES AL BORRADOR ANTERIOR
C1. (R2) Cada número del texto debe ir seguido de su fuente entre corchetes, p. ej. "0.954 ± 0.021 [Tabla E]".
    Un número sin etiqueta se considera un error. Antes de redactar, lista las tablas de la evidencia que vas a usar.
C2. (R7) Elimina "superó claramente", "superior", "significativo" y equivalentes. Cada comparación entre modelos
    debe escribir la diferencia de medias junto a la desviación entre pliegues y decir si la diferencia es mayor o
    menor que esa desviación. Si la evidencia trae comparaciones pliegue a pliegue, úsalas.
C3. (R6) Prohibido el léxico causal sobre variables: "causa", "determina", "provoca", "explica el tumor". Reescribe
    como "el modelo depende de…" o "la métrica cae al permutar…", siempre referido al modelo ajustado.
```

---

## Versión 3

Se mantienen la versión 1 y el bloque de la versión 2, y se agrega este bloque.

```text
CORRECCIONES ADICIONALES
C4. (R5) En la sección 11, trata MDI y permutación por separado: para cada una indica en qué datos se calcula, qué
    métrica usa, cuántas repeticiones y qué sesgo tiene. Usa los dos experimentos controlados (cardinalidad y copia
    casi idéntica) como evidencia de esos sesgos. No uses una medida para confirmar la otra.
C5. Estilo: frases concretas, sin muletillas ni vocabulario inflado, sin rayas largas como separador y con cierres
    específicos en cada párrafo, no genéricos.
C6. Antes de entregar el borrador, revísalo contra R1–R12 y lista cada incumplimiento con la frase exacta y la
    corrección. Después entrega el borrador ya corregido.
```

---

## Uso y verificación

El borrador de la versión 3 fue revisado por los autores contra la evidencia. Las cifras, referencias e interpretaciones verificadas, y las correcciones hechas, están en la Tabla 5 del reporte.
