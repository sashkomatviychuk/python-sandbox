from enum import Enum


class PizzaSize(Enum):
    SMALL = 1
    MEDIUM = 2
    LARGE = 3


class CrustType(Enum):
    WITH = 1
    WITHOUT = 2


class Pizza:
    __slots__ = ("size", "crust_type")

    def __init__(
        self, size: PizzaSize | None = None, crust_type: CrustType | None = None
    ) -> None:
        self.size = size
        self.crust_type = crust_type

    def set_size(self, size: PizzaSize):
        self.size = size
        return self

    def set_crust(self, crust: CrustType):
        self.crust_type = crust
        return self

    def __repr__(self) -> str:
        return f"Pizza(size={self.size},crust_type={self.crust_type})"


pizza = Pizza()
pizza.set_size(size=PizzaSize.LARGE).set_crust(CrustType.WITHOUT)
print(pizza)
