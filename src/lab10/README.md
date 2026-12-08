Лабораторная работа №10

Немного теории:

Стек (LIFO, последним пришел - первым ушел) - как стопка тарелок, кладем и снимаем только сверху. На list вершина - последний элемент, append и pop с конца стоят O(1), ничего сдвигать не надо.

Очередь (FIFO, первым пришел - первым ушел) - как очередь в магазине, добавляем в конец, забираем из начала. На list забрать из начала (pop(0)) стоит O(n), потому что все остальные элементы сдвигаются на одну позицию влево. collections.deque устроен как цепочка блоков с указателями на оба конца, поэтому append и popleft - O(1).

Связный список - узлы лежат в памяти где попало, каждый хранит значение и ссылку на следующий. Вставка в начало O(1) (новый узел просто ссылается на старую голову), а доступ по индексу O(n) - до i-го узла надо дойти от головы.

| Операция | list | deque | связный список |
|----------|------|-------|----------------|
| добавить в конец | O(1) | O(1) | O(n) (без хвоста) |
| добавить в начало | O(n) | O(1) | O(1) |
| снять с конца | O(1) | O(1) | O(n) |
| снять из начала | O(n) | O(1) | O(1) |
| доступ по индексу | O(1) | O(n) | O(n) |


Задание А (structures.py):

```python
from collections import deque

# ---------- стек (LIFO) на list, вершина - последний элемент st[-1] ----------


def stack_push(st: list, item) -> None:
    """Положить item на вершину стека. O(1)."""
    st.append(item)


def stack_pop(st: list):gi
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
```

Стек - это обычный list, создается как st = [], вершина st[-1]. stack_push делает append, stack_pop проверяет что стек не пустой и делает pop() с конца, на пустом кидает IndexError с понятным сообщением "stack_pop: стек пуст" вместо голого "pop from empty list". stack_peek возвращает st[-1] без удаления, а на пустом стеке None (не исключение). stack_is_empty - len(st) == 0. Очередь - deque, создается как q = deque(), голова слева. queue_enqueue делает append (в конец), queue_dequeue - popleft (из начала), на пустой IndexError. queue_peek - q[0] или None если пусто.

is_balanced - один проход со стеком: открывающую скобку кладем в стек, на закрывающей снимаем верхнюю и проверяем что это ее пара (словарь PAIRS закрывающая -> открывающая). Если стек пуст, когда пришла закрывающая, или пара не та - сразу False. Остальные символы пропускаем. В конце стек должен быть пустым, иначе остались незакрытые (как в "(("). На "([)]" ломается на ")": сверху лежит "[", а нужна "(".

```python
>>> is_balanced("([]{})"), is_balanced("([)]"), is_balanced("(("), is_balanced("")
(True, False, False, True)
```

★ rpn - калькулятор обратной польской записи: числа кладем в стек, на операторе снимаем два (сначала b, потом a, порядок важен для - и /), считаем a op b и кладем результат обратно. В конце в стеке должно остаться ровно одно число. rpn("3 4 + 2 *") = (3 + 4) * 2 = 14.0.


Задание В (linked_list.py):

```python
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
```

Node - единственный класс, у него только __init__, это просто запись из двух полей value и next. Список задается ссылкой на голову: Node или None для пустого. Все функции, которые могут поменять голову (prepend, append, insert, remove, reverse), возвращают новую голову, поэтому вызывать надо так: head = ll_prepend(head, x). Если написать просто ll_prepend(head, x), новый узел создастся, но имя head так и будет указывать на старую голову и узел потеряется.

ll_from_list - идет по значениям с конца и каждое ставит в начало, получается за O(n) (если делать ll_append в цикле было бы O(n²)). ll_to_list и ll_length - проход от головы, пока cur не None. ll_prepend - Node(value, head), O(1). ll_append - дойти до последнего узла (у которого next None) и повесить новый, O(n), для пустого списка новый узел и есть голова. ll_insert - idx == 0 это prepend, иначе идем до узла с индексом idx - 1 и вставляем новый узел между ним и его next. Если индекс отрицательный или дошли до None раньше времени - IndexError, так что разрешены ровно 0..len. ll_remove удаляет первое вхождение значения как list.remove, если значения нет - ValueError. Если удаляем голову - возвращаем head.next, иначе ищем узел перед нужным и перекидываем ссылку prev.next = prev.next.next. ll_reverse - на месте, тремя ссылками: запоминаем nxt = cur.next, разворачиваем cur.next = prev, сдвигаем prev и cur на шаг. В конце prev - новая голова. Новые узлы не создаются, значения никуда не копируются. ll_repr - "[1] -> [2] -> [3] -> None", для пустого "None".

★ ll_middle - два указателя: fast прыгает на 2 узла, slow на 1, когда fast дошел до конца, slow на середине. Один проход, при четной длине возвращается второй из двух средних. ll_has_cycle - алгоритм Флойда: если цикла нет, fast дойдет до None; если есть, fast зайдет в петлю и рано или поздно догонит slow (slow is fast). Множество посещенных узлов не нужно, память O(1). DoublyNode - узел двусвязного списка (value, prev, next), тоже только __init__. dll_from_list держит хвост, поэтому O(n), dll_append доходит до конца и связывает узлы в обе стороны, dll_repr выводит "None <- [A] <-> [B] <-> [C] -> None".


Задание С (bench.py):

```python
import timeit
from collections import deque

from src.lab04.io_txt_csv import write_csv
from src.lab10.linked_list import ll_prepend


def bench_queue(n: int) -> tuple[float, float]:
    """n раз list.pop(0) против n раз deque.popleft()."""
    lst = list(range(n))
    dq = deque(range(n))
    t_list = timeit.timeit(lambda: lst.pop(0), number=n)
    t_deque = timeit.timeit(lambda: dq.popleft(), number=n)
    return t_list, t_deque


def bench_prepend(n: int) -> tuple[float, float]:
    """n раз list.insert(0, x) против n раз head = ll_prepend(head, x)."""
    lst = []
    t_list = timeit.timeit(lambda: lst.insert(0, 1), number=n)

    def run_ll():
        head = None
        for x in range(n):
            head = ll_prepend(head, x)

    t_ll = timeit.timeit(run_ll, number=1)
    return t_list, t_ll


def main():
    rows = []
    for n in (10_000, 100_000):
        t_list, t_dq = bench_queue(n)
        rows.append(("queue pop(0) / popleft", n, t_list, t_dq))
    for n in (10_000, 100_000):
        t_list, t_ll = bench_prepend(n)
        rows.append(("insert(0) / ll_prepend", n, t_list, t_ll))

    rows = [(op, n, f"{a:.6f}", f"{b:.6f}", f"{a / b:.1f}") for op, n, a, b in rows]

    print(f"{'операция':<24} {'n':>7}  {'list, с':>10}  {'deque/ll, с':>11}  {'раз':>6}")
    print("-" * 66)
    for op, n, a, b, k in rows:
        print(f"{op:<24} {n:>7}  {a:>10}  {b:>11}  {k:>6}")

    write_csv(rows, "data/lab10/bench.csv", header=("operation", "n", "list", "deque_or_ll", "ratio"))
    print("\nСохранено в data/lab10/bench.csv")


if __name__ == "__main__":
    main()
```

bench_queue - список и deque из n элементов, timeit с number=n вызывает lst.pop(0) / dq.popleft() n раз, то есть очередь опустошается полностью. bench_prepend - n раз lst.insert(0, x) против n раз head = ll_prepend(head, x). Для связного списка весь цикл внутри одной функции и number=1, потому что head должен переприсваиваться (из lambda этого не сделать). В конце таблица (операция, n, list, deque/ll, во сколько раз) и сохранение в data/lab10/bench.csv через write_csv из лаб4.


Тест:
```
python -m src.lab10.structures
python -m src.lab10.linked_list
python -m src.lab10.bench
```

```
стек: [1, 2, 3] peek: 3
pop: 3 2 1 пуст: True
peek пустого: None
IndexError: stack_pop: стек пуст
очередь: ['a', 'b', 'c'] peek: a
dequeue: a b c пуста: True
IndexError: queue_dequeue: очередь пуста
is_balanced('([]{})') = True
is_balanced('([)]') = False
is_balanced('((') = False
is_balanced('') = True
is_balanced('f(a[i]) + {x}') = True
is_balanced(')(') = False
rpn("3 4 + 2 *") = 14.0
```

<img src="../../images/lab10/img01.png">

Стек, очередь и is_balanced.

```
ll_from_list([1, 2, 3]): [1] -> [2] -> [3] -> None  длина 3
ll_prepend(0):           [0] -> [1] -> [2] -> [3] -> None
ll_append(4):            [0] -> [1] -> [2] -> [3] -> [4] -> None
ll_insert(2, 99):        [0] -> [1] -> [99] -> [2] -> [3] -> [4] -> None
ll_remove(99):           [0] -> [1] -> [2] -> [3] -> [4] -> None
до ll_reverse:           [0] -> [1] -> [2] -> [3] -> [4] -> None
после ll_reverse:        [4] -> [3] -> [2] -> [1] -> [0] -> None
ll_to_list:              [4, 3, 2, 1, 0]
пустой:                  None
IndexError: ll_insert: индекс 10 вне диапазона
ValueError: ll_remove: 42 нет в списке
ll_middle([1..5]): 3
цикл без петли: False
цикл с петлей:  True
dll: None <- [A] <-> [B] <-> [C] -> None
```

<img src="../../images/lab10/img02.png">

ll_repr до и после ll_reverse и остальные функции списка.

```
операция                       n     list, с  deque/ll, с     раз
------------------------------------------------------------------
queue pop(0) / popleft     10000    0.004848     0.000258    18.8
queue pop(0) / popleft    100000    0.555213     0.002686   206.7
insert(0) / ll_prepend     10000    0.009300     0.001247     7.5
insert(0) / ll_prepend    100000    1.003546     0.011052    90.8

Сохранено в data/lab10/bench.csv
```

<img src="../../images/lab10/img03.png">

Таблица бенчмарка.


Выводы:

pop(0) у list медленный, потому что list в Python это массив подряд лежащих ссылок, и после удаления первого элемента все остальные сдвигаются на одну позицию влево, это O(n) на одну операцию, а n раз подряд - O(n²). По замеру при росте n в 10 раз (с 10 000 до 100 000) n раз pop(0) замедлился с 0.0048 до 0.5552 с, то есть в ~115 раз, почти как 10² = 100. deque.popleft() просто сдвигает указатель на левый конец, O(1), и n раз popleft вырос в ~10 раз, то есть линейно. На 100 000 элементов deque быстрее в 206.7 раз, и разница будет только расти, поэтому очередь надо делать на deque, а не на list.

С вставкой в начало то же самое: list.insert(0, x) сдвигает все элементы вправо, n вставок это O(n²), время выросло в ~108 раз (0.0093 -> 1.0035 с). ll_prepend не становится медленнее с ростом n, потому что он вообще не смотрит на остальной список: создает один узел и ставит в next ссылку на старую голову, это всегда одно и то же количество действий, O(1). Поэтому n вставок растут линейно - в ~9 раз при росте n в 10 раз. На 10 000 связный список выигрывает в 7.5 раз, на 100 000 уже в 90.8 раз. При этом за O(1) вставку платим тем, что доступ по индексу в связном списке O(n), а у list O(1), так что какая структура лучше зависит от того, какие операции нужны чаще.
