
import xml.etree.ElementTree as ET
from typing import Any

from etl_utils.file_parser.base_parser import BaseParser


class XMLParser(BaseParser):

    def parse(self) -> list[dict[str, Any]]:

        self.validate_file()

        try:

            tree = ET.parse(self.file_path)
            root = tree.getroot()

            records = []

            for element in root:

                record = {}

                for child in element:

                    record[child.tag] = child.text

                records.append(record)

            return records

        except ET.ParseError as error:

            raise ValueError(
                f"Invalid XML file: {error}"
            ) from error
