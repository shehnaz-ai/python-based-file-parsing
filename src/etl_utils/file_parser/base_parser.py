
from abc import ABC, abstractmethod
from pathlib import Path
from typing import Any


class BaseParser(ABC):

    def __init__(self, file_path: str):

        self.file_path = Path(file_path)

    def validate_file(self):

        if not self.file_path.exists():
            raise FileNotFoundError(
                f"File not found: {self.file_path}"
            )

        if not self.file_path.is_file():
            raise ValueError(
                f"Not a valid file: {self.file_path}"
            )

    @abstractmethod
    def parse(self) -> list[dict[str, Any]]:
        """
        Parse the input file and return standardized records.
        """
        pass
