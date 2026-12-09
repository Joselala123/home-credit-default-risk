from pathlib import Path

import pandas as pd

from home_credit_default_risk.config import PARQUET_DIR


def load_parquet(path):
    """Load existing Parquet or convert CSV to Parquet and load it."""

    path = Path(path)

    PARQUET_DIR.mkdir(parents=True, exist_ok=True)
    parquet_path = PARQUET_DIR / f"{path.stem}.parquet"

    if not parquet_path.exists():
        df = pd.read_csv(path)

        df.to_parquet(
            parquet_path,
            engine="pyarrow",
            compression="snappy",
            index=False
        )

    return pd.read_parquet(parquet_path, engine="pyarrow")