from __future__ import annotations
from typing import Generic, Optional, TypeVar


T = TypeVar("T")


class Node(Generic[T]):
    __slots__ = ("value", "next")

    def __init__(self, value: T, next: Optional[Node[T]] = None):
        self.value = value
        self.next = next


class Queue(Generic[T]):
    __slots__ = ("_top", "_tail", "_size")

    def __init__(self):
        self._top: Optional[Node[T]] = None
        self._tail: Optional[Node[T]] = None
        self._size: int = 0

    def enqueue(self, value: T):
        node = Node(value)

        if not self._top:
            self._top = node

        if not self._tail:
            self._tail = node
        else:
            self._tail.next = node
            self._tail = node

        self._size += 1

    def dequeue(self) -> Optional[Node[T]]:
        if not self._top:
            self._tail = None
            return None

        top = self._top
        self._top = self._top.next

        return top

    def top(self) -> Optional[Node[T]]:
        return self._top

    def get_size(self) -> int:
        return self._size

    def __repr__(self) -> str:
        top = self._top
        repr = ""

        if not top:
            return "Queue()"

        while top:
            repr += f"{top.value}"
            if top.next:
                repr += ", "
            top = top.next

        return f"Queue({repr})"


queue = Queue[int]()
queue.enqueue(1)
queue.enqueue(2)
queue.enqueue(3)
print(queue)
queue.dequeue()
print(queue)
