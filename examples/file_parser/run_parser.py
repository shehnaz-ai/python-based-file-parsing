
import json
from pathlib import Path

from etl_utils.file_parser.parser_factory import FileParserFactory


def main():

    input_dir = Path("data/file_parser/input")

    for file_path in input_dir.iterdir():

        if not file_path.is_file():
            continue

        try:

            parser = FileParserFactory.get_parser(
                str(file_path)
            )

            records = parser.parse()

            print(f"\nFile: {file_path.name}")
            print(f"Records extracted: {len(records)}")

            print(
                json.dumps(
                    records[:2],
                    indent=4,
                    default=str
                )
            )

        except Exception as error:

            print(
                f"Failed to process {file_path.name}: {error}"
            )


if __name__ == "__main__":
    main()
