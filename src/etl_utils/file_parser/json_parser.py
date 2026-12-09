
import json
from typing import Any

from etl_utils.file_parser.base_parser import BaseParser


class JSONParser(BaseParser):

    def parse(self) -> list[dict[str, Any]]:

        self.validate_file()

        try:

            with self.file_path.open(
                    "r",
                    encoding="utf-8"
            ) as file:

                data = json.load(file)

            if isinstance(data, dict):
                return [data]

            if isinstance(data, list):

                if not all(isinstance(row, dict) for row in data):
                    raise ValueError(
                        "JSON array must contain objects"
                    )

                return data

            raise ValueError(
                "JSON must contain an object or array of objects"
            )

        except json.JSONDecodeError as error:

            raise ValueError(
                f"Invalid JSON file: {error}"
            ) from error
