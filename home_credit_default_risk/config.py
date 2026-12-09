from pathlib import Path

# General configuration
RANDOM_SEED = 42
N_JOBS = 8

# Project root
PROJ_ROOT = Path(__file__).resolve().parents[1]

# Data paths
DATA_DIR = PROJ_ROOT / "data"

RAW_DATA_DIR = DATA_DIR / "raw"
INTERIM_DATA_DIR = DATA_DIR / "interim"
PROCESSED_DATA_DIR = DATA_DIR / "processed"
EXTERNAL_DATA_DIR = DATA_DIR / "external"

PARQUET_DIR = INTERIM_DATA_DIR / "parquet"

# Models
MODELS_DIR = PROJ_ROOT / "models"

# Reports
REPORTS_DIR = PROJ_ROOT / "reports"
FIGURES_DIR = REPORTS_DIR / "figures"
PREDICTIONS_DIR = REPORTS_DIR / "predictions"
METRICS_DIR = REPORTS_DIR / "metrics"

# References
REFERENCES_DIR = PROJ_ROOT / "references"