
import pandas as pd
from typing import Any

from etl_utils.file_parser.base_parser import BaseParser


class ExcelParser(BaseParser):

    def parse(self) -> list[dict[str, Any]]:

        self.validate_file()

        try:

            dataframe = pd.read_excel(
                self.file_path,
                engine="openpyxl"
            )

            dataframe = dataframe.astype(object).where(
                pd.notna(dataframe),
                None
            )

            return dataframe.to_dict(orient="records")

        except Exception as error:

            raise ValueError(
                f"Excel parsing failed: {error}"
            ) from error
