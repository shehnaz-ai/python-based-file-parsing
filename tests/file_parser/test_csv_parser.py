
import pytest

from etl_utils.file_parser.csv_parser import CSVParser


def test_csv_parser_reads_records(tmp_path):

    file_path = tmp_path / "employees.csv"

    file_path.write_text(
        "employee_id,name,department\n"
        "101,John,IT\n"
        "102,David,HR\n",
        encoding="utf-8"
    )

    parser = CSVParser(str(file_path))

    records = parser.parse()

    assert len(records) == 2

    assert records[0]["employee_id"] == "101"

    assert records[0]["name"] == "John"


def test_csv_parser_file_not_found():

    parser = CSVParser("missing.csv")

    with pytest.raises(FileNotFoundError):
        parser.parse()


def test_csv_parser_empty_file(tmp_path):

    file_path = tmp_path / "empty.csv"

    file_path.write_text("", encoding="utf-8")

    parser = CSVParser(str(file_path))

    with pytest.raises(ValueError):
        parser.parse()
