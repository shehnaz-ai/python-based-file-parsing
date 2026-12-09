
from pathlib import Path

from etl_utils.file_parser.csv_parser import CSVParser
from etl_utils.file_parser.json_parser import JSONParser
from etl_utils.file_parser.xml_parser import XMLParser
from etl_utils.file_parser.excel_parser import ExcelParser
from etl_utils.file_parser.parquet_parser import ParquetParser


class FileParserFactory:

    PARSERS = {
        ".csv": CSVParser,
        ".json": JSONParser,
        ".xml": XMLParser,
        ".xlsx": ExcelParser,
        ".parquet": ParquetParser
    }

    @classmethod
    def get_parser(cls, file_path: str):

        extension = Path(file_path).suffix.lower()

        parser_class = cls.PARSERS.get(extension)

        if parser_class is None:

            raise ValueError(
                f"Unsupported file format: {extension}"
            )

        return parser_class(file_path)
