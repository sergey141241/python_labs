class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next


def ll_from_list(values) -> Node | None:
    """[1, 2, 3] -> [1] -> [2] -> [3] -> None; [] -> None"""
    head = None
    # идем с конца и каждый раз ставим узел в начало, так получается O(n)
    for v in reversed(list(values)):
        head = Node(v, head)
    return head


def ll_to_list(head: Node | None) -> list:
    result = []
    cur = head
    while cur is not None:
        result.append(cur.value)
        cur = cur.next
    return result


def ll_length(head: Node | None) -> int:
    n = 0
    cur = head
    while cur is not None:
        n += 1
        cur = cur.next
    return n


def ll_prepend(head: Node | None, value) -> Node:
    """Вставка в начало за O(1), возвращает новую голову."""
    return Node(value, head)


def ll_append(head: Node | None, value) -> Node:
    """Вставка в конец за O(n), возвращает голову (для пустого списка - новую)."""
    node = Node(value)
    if head is None:
        return node
    cur = head
    while cur.next is not None:
        cur = cur.next
    cur.next = node
    return head


def ll_insert(head: Node | None, idx: int, value) -> Node:
    """Вставить value так, чтобы он оказался на позиции idx (0 <= idx <= len)."""
    if idx < 0:
        raise IndexError(f"ll_insert: индекс {idx} вне диапазона")
    if idx == 0:
        return ll_prepend(head, value)
    # доходим до узла idx - 1
    cur = head
    for _ in range(idx - 1):
        if cur is None:
            break
        cur = cur.next
    if cur is None:
        raise IndexError(f"ll_insert: индекс {idx} вне диапазона")
    cur.next = Node(value, cur.next)
    return head


def ll_remove(head: Node | None, value) -> Node | None:
    """Удалить первое вхождение value, как list.remove: если нет - ValueError."""
    if head is None:
        raise ValueError(f"ll_remove: {value!r} нет в списке")
    if head.value == value:
        return head.next
    prev = head
    while prev.next is not None:
        if prev.next.value == value:
            prev.next = prev.next.next
            return head
        prev = prev.next
    raise ValueError(f"ll_remove: {value!r} нет в списке")


def ll_reverse(head: Node | None) -> Node | None:
    """Разворот на месте тремя ссылками prev / cur / nxt, возвращает новую голову."""
    prev = None
    cur = head
    while cur is not None:
        nxt = cur.next
        cur.next = prev
        prev = cur
        cur = nxt
    return prev


def ll_repr(head: Node | None) -> str:
    """[1] -> [2] -> [3] -> None; для пустого списка None"""
    parts = []
    cur = head
    while cur is not None:
        parts.append(f"[{cur.value}]")
        cur = cur.next
    parts.append("None")
    return " -> ".join(parts)


# ---------- ★ ----------


def ll_middle(head: Node | None) -> Node | None:
    """Средний узел за один проход: fast прыгает на 2, slow на 1.
    При четной длине - второй из двух средних."""
    slow = fast = head
    while fast is not None and fast.next is not None:
        slow = slow.next
        fast = fast.next.next
    return slow


def ll_has_cycle(head: Node | None) -> bool:
    """Алгоритм Флойда: если цикл есть, быстрый указатель догонит медленный."""
    slow = fast = head
    while fast is not None and fast.next is not None:
        slow = slow.next
        fast = fast.next.next
        if slow is fast:
            return True
    return False


class DoublyNode:
    def __init__(self, value, prev=None, next=None):
        self.value = value
        self.prev = prev
        self.next = next


def dll_append(head: DoublyNode | None, value) -> DoublyNode:
    node = DoublyNode(value)
    if head is None:
        return node
    cur = head
    while cur.next is not None:
        cur = cur.next
    cur.next = node
    node.prev = cur
    return head


def dll_from_list(values) -> DoublyNode | None:
    head = None
    tail = None
    # держим хвост, чтобы не бегать до конца каждый раз
    for v in values:
        node = DoublyNode(v, prev=tail)
        if tail is None:
            head = node
        else:
            tail.next = node
        tail = node
    return head


def dll_repr(head: DoublyNode | None) -> str:
    """None <- [A] <-> [B] <-> [C] -> None"""
    if head is None:
        return "None"
    parts = []
    cur = head
    while cur is not None:
        parts.append(f"[{cur.value}]")
        cur = cur.next
    return "None <- " + " <-> ".join(parts) + " -> None"


if __name__ == "__main__":
    head = ll_from_list([1, 2, 3])
    print("ll_from_list([1, 2, 3]):", ll_repr(head), " длина", ll_length(head))
    head = ll_prepend(head, 0)
    print("ll_prepend(0):          ", ll_repr(head))
    head = ll_append(head, 4)
    print("ll_append(4):           ", ll_repr(head))
    head = ll_insert(head, 2, 99)
    print("ll_insert(2, 99):       ", ll_repr(head))
    head = ll_remove(head, 99)
    print("ll_remove(99):          ", ll_repr(head))
    print("до ll_reverse:          ", ll_repr(head))
    head = ll_reverse(head)
    print("после ll_reverse:       ", ll_repr(head))
    print("ll_to_list:             ", ll_to_list(head))
    print("пустой:                 ", ll_repr(ll_from_list([])))
    try:
        ll_insert(head, 10, "x")
    except IndexError as e:
        print("IndexError:", e)
    try:
        ll_remove(head, 42)
    except ValueError as e:
        print("ValueError:", e)

    print("ll_middle([1..5]):", ll_middle(ll_from_list([1, 2, 3, 4, 5])).value)
    loop = ll_from_list([1, 2, 3, 4])
    print("цикл без петли:", ll_has_cycle(loop))
    loop.next.next.next.next = loop.next  # 4 -> 2
    print("цикл с петлей: ", ll_has_cycle(loop))
    print("dll:", dll_repr(dll_append(dll_from_list(["A", "B"]), "C")))
