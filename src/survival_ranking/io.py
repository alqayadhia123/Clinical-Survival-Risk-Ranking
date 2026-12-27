"""Explicit data loading; never downloads or relocates competition data."""
from __future__ import annotations

import os
from pathlib import Path

import pandas as pd


TABLE_NAMES = ("ECG", "ECOG", "PriorMED", "PriorRAD", "PriorSUR", "QS1", "QS2", "VS")


def data_root() -> Path:
    value = os.environ.get("COMPETITION_DATA_DIR")
    if not value:
        raise EnvironmentError("Set COMPETITION_DATA_DIR to the local competition input directory.")
    root = Path(value).expanduser().resolve()
    if not root.is_dir():
        raise FileNotFoundError(f"Competition data directory does not exist: {root}")
    return root


def read_csv_required(path: Path) -> pd.DataFrame:
    if not path.is_file():
        raise FileNotFoundError(f"Required input file not found: {path}")
    return pd.read_csv(path)


def load_core(root: Path | None = None) -> tuple[pd.DataFrame, pd.DataFrame, pd.DataFrame]:
    root = root or data_root()
    train = read_csv_required(root / "train.csv")
    test = read_csv_required(root / "test.csv")
    sample = read_csv_required(root / "sample_submission.csv")
    return train, test, sample


def load_auxiliary(root: Path | None = None) -> dict[str, pd.DataFrame]:
    root = root or data_root()
    tables = {}
    for name in TABLE_NAMES:
        path = root / f"{name}.csv"
        if path.is_file():
            tables[name] = pd.read_csv(path)
    return tables
