from collections import deque

# ---------- стек (LIFO) на list, вершина - последний элемент st[-1] ----------


def stack_push(st: list, item) -> None:
    """Положить item на вершину стека. O(1)."""
    st.append(item)


def stack_pop(st: list):
    """Снять верхний элемент и вернуть его. Пустой стек - IndexError. O(1)."""
    if not st:
        raise IndexError("stack_pop: стек пуст")
    return st.pop()


def stack_peek(st: list):
    """Верхний элемент без удаления, для пустого стека None. O(1)."""
    if not st:
        return None
    return st[-1]


def stack_is_empty(st: list) -> bool:
    return len(st) == 0


# ---------- очередь (FIFO) на deque, голова - левый край ----------


def queue_enqueue(q: deque, item) -> None:
    """Добавить item в конец очереди. O(1)."""
    q.append(item)


def queue_dequeue(q: deque):
    """Взять элемент из начала очереди. Пустая очередь - IndexError. O(1)."""
    if not q:
        raise IndexError("queue_dequeue: очередь пуста")
    return q.popleft()


def queue_peek(q: deque):
    """Первый элемент без удаления, для пустой очереди None. O(1)."""
    if not q:
        return None
    return q[0]


def queue_is_empty(q: deque) -> bool:
    return len(q) == 0


# ---------- задачи на стек ----------

PAIRS = {")": "(", "]": "[", "}": "{"}


def is_balanced(s: str) -> bool:
    """Правильная ли скобочная последовательность из (), [], {}.

    is_balanced("([]{})") -> True
    is_balanced("([)]") -> False
    is_balanced("((") -> False
    is_balanced("") -> True
    """
    st = []
    for ch in s:
        if ch in "([{":
            stack_push(st, ch)
        elif ch in PAIRS:
            if stack_is_empty(st) or stack_pop(st) != PAIRS[ch]:
                return False
    return stack_is_empty(st)


def rpn(expr: str) -> float:
    """★ Калькулятор обратной польской записи. rpn("3 4 + 2 *") -> 14.0"""
    st = []
    for tok in expr.split():
        if tok in ("+", "-", "*", "/"):
            if len(st) < 2:
                raise ValueError(f"rpn: не хватает операндов для '{tok}'")
            b = stack_pop(st)
            a = stack_pop(st)
            if tok == "+":
                stack_push(st, a + b)
            elif tok == "-":
                stack_push(st, a - b)
            elif tok == "*":
                stack_push(st, a * b)
            else:
                if b == 0:
                    raise ZeroDivisionError("rpn: деление на ноль")
                stack_push(st, a / b)
        else:
            try:
                stack_push(st, float(tok))
            except ValueError:
                raise ValueError(f"rpn: непонятный токен '{tok}'")
    if len(st) != 1:
        raise ValueError(f"rpn: в конце в стеке {len(st)} значений, ожидалось 1")
    return stack_pop(st)


if __name__ == "__main__":
    st = []
    for x in (1, 2, 3):
        stack_push(st, x)
    print("стек:", st, "peek:", stack_peek(st))
    print("pop:", stack_pop(st), stack_pop(st), stack_pop(st), "пуст:", stack_is_empty(st))
    print("peek пустого:", stack_peek(st))
    try:
        stack_pop(st)
    except IndexError as e:
        print("IndexError:", e)

    q = deque()
    for x in ("a", "b", "c"):
        queue_enqueue(q, x)
    print("очередь:", list(q), "peek:", queue_peek(q))
    print("dequeue:", queue_dequeue(q), queue_dequeue(q), queue_dequeue(q), "пуста:", queue_is_empty(q))
    try:
        queue_dequeue(q)
    except IndexError as e:
        print("IndexError:", e)

    for s in ("([]{})", "([)]", "((", "", "f(a[i]) + {x}", ")("):
        print(f"is_balanced({s!r}) = {is_balanced(s)}")

    print('rpn("3 4 + 2 *") =', rpn("3 4 + 2 *"))
