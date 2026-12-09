# Home Credit Default Risk

Estimación de la probabilidad de que un solicitante de un producto crediticio (como un préstamo) presente dificultades de pago, mediante la construcción de **modelos matemáticos respaldados por datos.**

**Estado del proyecto: en desarrollo.** Actualmente se trabaja en el análisis exploratorio de datos y en la construcción de modelos base. Los objetivos, evaluaciones y comparaciones descritos a continuación corresponden al trabajo que se propone realizar, todavía no son resultados ni conclusiones definitivas.

## Contexto y planteamiento del problema

Las instituciones financieras están expuestas al riesgo de que los clientes presenten dificultades para cumplir con sus obligaciones de pago. La evaluación de la habilidad de pagar de una persona suele **depender fuertemente del historial crediticio**, lo que puede limitar la capacidad de evaluar a personas que no cuentan con uno establecido.

El propósito de este proyecto es la **construcción de modelos matemáticos respaldados por datos, capaces de estimar la probabilidad de que un solicitante presente dificultades de pago**, mediante técnicas estadísticas y de Machine Learning.

Se investigará el aporte predictivo de **características personales y sociales que no estén directamente relacionadas con el historial crediticio.** Por ejemplo, `OBS_30_CNT_SOCIAL_CIRCLE` recoge información sobre atrasos de 30 días en el entorno social del solicitante. Se buscará así **representar a personas sin historial crediticio establecido**, sin dejar de considerar tanto la información crediticia disponible como su ausencia. 

## Objetivos

- Desarrollar modelos predictivos mediante el análisis exploratorio de datos, el estudio del comportamiento de los solicitantes y la ingeniería de características.
- Evaluar el impacto del *feature engineering*, comparando modelos con variables originales y derivadas.
- Comparar diferentes algoritmos de Machine Learning para identificar los de mejor rendimiento predictivo para este problema en especifico.
- Evaluar el desempeño de los modelos en solicitantes con y sin historial crediticio establecido.
- Evaluar el rendimiento del modelo en solicitantes con antecedentes de incumplimiento crediticio, con el fin de medir que tanto "perdonar" **errores financieros del pasado** y reconocer  **mejoras en su estado financiero**.
- Interpretar las predicciones e identificar los principales factores asociados con las dificultades de pago.

## Evaluación diferenciada del riesgo crediticio

Además del rendimiento global, **se evaluará el desempeño predictivo de los modelos por separado en solicitantes con y sin historial crediticio establecido**. Como criterio inicial para el segundo grupo, se considerará la ausencia simultánea de las tres puntuaciones externas (`EXT_SOURCE_1`, `EXT_SOURCE_2` y `EXT_SOURCE_3`) y de registros de préstamos anteriores en las fuentes analizadas.

Si los modelos presentan un rendimiento inferior en alguno de los grupos, esta diferencia se destacará explícitamente en los resultados y conclusiones. Se buscará comprender en qué perfiles las estimaciones son menos confiables y qué implicaciones tendría esto para la toma de decisiones crediticias.

Se contempla utilizar ROC-AUC y otras métricas de clasificación. 

## Datos y metodología

Los datos proceden de la competición [Home Credit Default Risk de Kaggle](https://www.kaggle.com/competitions/home-credit-default-risk). Incluyen solicitudes de crédito, registros de préstamos anteriores, balances y comportamiento histórico de pago.

La variable objetivo `TARGET` identifica dificultades de pago según la definición de la competición (`1`: presenta dificultades; `0`: demás casos).

El desarrollo contempla el análisis exploratorio, preprocesamiento, construcción de modelos base, ingeniería de características, optimización de hiperparámetros, evaluación global y por grupos, e interpretación de resultados.

## Estructura del proyecto

Organización basada en Cookiecutter Data Science:

```text
home-credit-default-risk/
├── data/                      # Datos originales e intermedios
├── home_credit_default_risk/  # Código Python reutilizable
├── notebooks/                 # Análisis y experimentación
├── models/                    # Modelos entrenados
├── references/                # Diccionario de datos y referencias
├── reports/                   # Resultados y visualizaciones
├── environment.yml            # Dependencias de Conda
├── pyproject.toml             # Configuración del paquete
└── README.md
```

### Notebooks

- [01 — Introducción y carga de datos](notebooks/01-introduction-and-loading-data.ipynb).
- [02 — Análisis exploratorio de datos](notebooks/02-exploratory-data-analysis.ipynb).
- [03 — Modelos base](notebooks/03-baseline-models.ipynb).

## Instalación y ejecución

Tecnologías principales: Python 3.12, Pandas, NumPy, PyArrow, Matplotlib, Seaborn, Scikit-learn, Optuna y JupyterLab.

Desde la raíz del proyecto, crear y activar el entorno:

```bash
conda env create -f environment.yml
conda activate home-credit-default-risk
```

Descargar los [datos de Kaggle](https://www.kaggle.com/competitions/home-credit-default-risk/data) y colocar los CSV de las tablas en `data/raw/` y el diccionario de datos en `references/`. Los archivos Parquet se generan durante la carga en `data/interim/parquet/`.

Abrir los notebooks en orden numérico:

```bash
jupyter lab
```

## Progreso

- [X] Definición del problema y organización inicial del proyecto.
- [X] Carga de datos.
- [ ] Análisis exploratorio, preprocesamiento y modelos base (EN DESARROLLO).
- [ ] Ingeniería de características y comparación de modelos.
- [ ] Evaluación final, calibración y análisis por perfiles crediticios.
- [ ] Interpretación de resultados y conclusiones.
