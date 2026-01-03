from __future__ import annotations
from operations import add


file_path = "main.py"


class TestClass:
    def __init__(self) -> None:
        print("Object constructor")

    def __del__(self) -> None:
        print("Object destroyed")


def main():
    print(add(1, 2))

    test_class = TestClass()
    del test_class


if __name__ == "__main__":
    main()
