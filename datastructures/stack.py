from __future__ import annotations
from typing import Generic, Optional, TypeVar


T = TypeVar("T")


class Node(Generic[T]):
    __slots__ = ("value", "next")

    def __init__(self, value: T, next: Optional[Node[T]] = None):
        self.value = value
        self.next = next


class Stack(Generic[T]):
    __slots__ = ("_top", "_size")

    def __init__(self):
        self._top: Optional[Node[T]] = None
        self._size: int = 0

    def push(self, value: T):
        node = Node(value)
        node.next = self._top

        self._top = node
        self._size += 1

    def pop(self) -> Optional[T]:
        if not self._top:
            return None

        node = self._top
        self._top = self._top.next
        self._size -= 1

        return node.value

    def top(self) -> Optional[T]:
        if not self._top:
            return None
        return self._top.value

    def __repr__(self) -> str:
        top = self._top
        repr = ""

        if not top:
            return "Stack()"

        while top:
            repr += f"{top.value}"
            if top.next:
                repr += ", "
            top = top.next

        return f"Stack({repr})"


stack = Stack[int]()
stack.push(1)
stack.push(2)
stack.push(3)
print("top:", stack.top())
print(stack)
print("pop:", stack.pop())
print(stack)
