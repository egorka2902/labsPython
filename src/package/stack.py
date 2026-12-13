from .errors import EmptyLst


class Stack:
    """Stack
    рперации:
    push(x) — добавить элемент на верх
    pop()   — извлечь и вернуть верхний элемент
    peek()  — вернуть верхний элемент не удаляя его
    len(s)  — количество элементов
    bool(s) — True если не пуст , иначе False

    raise:
        EmptyLst: pop() или peek() на пустом стеке.
    """

    def __init__(self):
        self._data = []

    def push(self, value):
        self._data.append(value)

    def pop(self):
        if not self._data:
            raise EmptyLst("stack is empty")
        return self._data.pop()

    def peek(self):
        if not self._data:
            raise EmptyLst("stack is empty")
        return self._data[-1]

    def __len__(self):
        return len(self._data)

    def __bool__(self):
        return len(self._data) > 0

    def __repr__(self):
        return f"Stack({self._data})"