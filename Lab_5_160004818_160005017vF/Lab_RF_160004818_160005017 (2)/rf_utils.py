"""utilidades del laboratorio de bosques aleatorios (práctica 07).

el ajuste interno de cada modelo es pequeño a propósito: la comparación de la
actividad 5.4 usa validación cruzada anidada y la externa ya es lo bastante
costosa. el escalamiento vive dentro del pipeline solo donde hace falta.
"""

from sklearn.ensemble import RandomForestClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import GridSearchCV
from sklearn.neighbors import KNeighborsClassifier
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.svm import SVC
from sklearn.tree import DecisionTreeClassifier


def _con_escalado(estimador):
    # lr, knn y svm dependen de distancias o de la escala de las variables;
    # el escalador va dentro del pipeline para que se ajuste en cada pliegue
    return Pipeline([("escala", StandardScaler()), ("modelo", estimador)])


def modelos_comparacion(semilla=42, n_jobs=-1):
    """diccionario de clasificadores con su ajuste interno pequeño (3 pliegues).

    arbol y bosque quedan sin escalar: las particiones ortogonales de un árbol
    son invariantes a cambios de escala, así que un scaler no aportaría nada.
    """
    return {
        "Random Forest": GridSearchCV(
            RandomForestClassifier(random_state=semilla, n_jobs=n_jobs),
            {"max_features": ["sqrt", "log2"]},
            cv=3,
            n_jobs=n_jobs,
        ),
        "Árbol": GridSearchCV(
            DecisionTreeClassifier(random_state=semilla),
            {"max_depth": [None, 5, 10]},
            cv=3,
            n_jobs=n_jobs,
        ),
        "Logistic Regression": GridSearchCV(
            _con_escalado(LogisticRegression(max_iter=5000)),
            {"modelo__C": [0.1, 1, 10]},
            cv=3,
            n_jobs=n_jobs,
        ),
        "K-NN": GridSearchCV(
            _con_escalado(KNeighborsClassifier()),
            {"modelo__n_neighbors": [3, 5, 11]},
            cv=3,
            n_jobs=n_jobs,
        ),
        "SVM": GridSearchCV(
            _con_escalado(SVC()),
            {"modelo__C": [0.1, 1, 10]},
            cv=3,
            n_jobs=n_jobs,
        ),
    }
