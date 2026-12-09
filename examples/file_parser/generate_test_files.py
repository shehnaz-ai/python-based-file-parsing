
import pandas as pd

from pathlib import Path


input_dir = Path("data/file_parser/input")

df = pd.read_csv(input_dir / "employees.csv")

df.to_excel(
    input_dir / "employees.xlsx",
    index=False
)

df.to_parquet(
    input_dir / "employees.parquet",
    index=False,
    engine="pyarrow"
)

print("Excel and Parquet test files created!")
