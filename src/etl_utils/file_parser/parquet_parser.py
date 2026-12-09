
import pandas as pd
from typing import Any

from etl_utils.file_parser.base_parser import BaseParser


class ParquetParser(BaseParser):

    def parse(self) -> list[dict[str, Any]]:

        self.validate_file()

        try:

            dataframe = pd.read_parquet(
                self.file_path,
                engine="pyarrow"
            )

            dataframe = dataframe.astype(object).where(
                pd.notna(dataframe),
                None
            )

            return dataframe.to_dict(orient="records")

        except Exception as error:

            raise ValueError(
                f"Parquet parsing failed: {error}"
            ) from error
