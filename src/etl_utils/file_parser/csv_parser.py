import csv
from typing import Any

from etl_utils.file_parser.base_parser import BaseParser

class CSVParser(BaseParser):
    """Parser for CSV files."""

    def parse(self) -> list[dict[str, Any]]:
        """Parse the CSV file and return a list of records."""
        self.validate_file()

        records = []
        try:

            with self.file_path.open(
                    mode="r",
                    encoding="utf-8-sig",
                    newline=""
            ) as file:

                reader = csv.DictReader(file)

                if not reader.fieldnames:
                    raise ValueError(
                        "CSV file has no header"
                    )

                for row in reader:

                    records.append(dict(row))

        except UnicodeDecodeError as error:

            raise ValueError(
                f"Unable to decode CSV file: {error}"
            ) from error

        except csv.Error as error:

            raise ValueError(
                f"Invalid CSV file: {error}"
            ) from error

        return records