"""Simple in-memory todo service used by the internal team dashboard."""
from dataclasses import dataclass, field
from itertools import count

_ids = count(1)


@dataclass
class Todo:
    title: str
    done: bool = False
    id: int = field(default_factory=lambda: next(_ids))


class TodoService:
    def __init__(self) -> None:
        self._items: dict[int, Todo] = {}

    def create(self, title: str) -> Todo:
        if not title.strip():
            raise ValueError("title must not be empty")
        todo = Todo(title=title.strip())
        self._items[todo.id] = todo
        return todo

    def complete(self, todo_id: int) -> Todo:
        todo = self._items[todo_id]
        todo.done = True
        return todo

    def list(self) -> list[Todo]:
        return list(self._items.values())
