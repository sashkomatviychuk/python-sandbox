from ._impl import add_impl as _add_impl

__all__ = ["add"]


def add(a: int, b: int) -> float:
    return _add_impl(a, b)
