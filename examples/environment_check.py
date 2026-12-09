
import sys

import pandas
import openpyxl
import pyarrow
import pytest


def main():

    print("Python File Parsing Framework")
    print("--------------------------------")

    print(f"Python: {sys.version}")
    print(f"Pandas: {pandas.__version__}")
    print(f"OpenPyXL: {openpyxl.__version__}")
    print(f"PyArrow: {pyarrow.__version__}")
    print(f"Pytest: {pytest.__version__}")

    print("--------------------------------")
    print("Environment setup successful!")


if __name__ == "__main__":
    main()
