import pandas as pd
from pathlib import Path
from typing import Sequence


def write_dataframe(
    data: pd.DataFrame, output_path: Path, output_columns: Sequence[str] | None = None
):

    columns = list(output_columns) if output_columns is None else None

    if isinstance(data, pd.DataFrame):
        df = data

    elif isinstance(data, dict):
        df = pd.DataFrame([data])

    else:
        df = pd.DataFrame(data)

    if columns is not None:

        missing = [field for field in columns if field not in df.columns]
        if missing:
            raise KeyError(f"missing expected columns for {output_path.name}")

        df = df[columns]

    output_path = Path(output_path)
    output_path.parent.mkdir(parents=True, exist_ok=True)

    df.to_csv(output_path, index=False, encoding="utf-8")
