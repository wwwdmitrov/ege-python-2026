# Задания 19–21. Игры с выигрышной стратегией
# Шаблон: m — число ходов вперёд; чётное m => ход делал первый игрок

# --- Игра 1: одна куча, убрать 3 / убрать 7 / разделить на 4 ---
def f(s, m):
    if s <= 15:
        return m % 2 == 0
    if m == 0:
        return False
    h = [f(s - 3, m - 1), f(s - 7, m - 1), f(s // 4, m - 1)]
    return any(h) if m % 2 else all(h)

for s in range(16, 5001):
    if f(s, 2):                          # задание 19
        print('19:', s)
for s in range(16, 5001):
    if not f(s, 1) and f(s, 3):          # задание 20
        print('20:', s)
for s in range(16, 5001):
    if not f(s, 2) and f(s, 4):          # задание 21
        print('21:', s)

# --- Игра 2: две кучи, +1 или удвоить; цель >= 171 ---
from functools import lru_cache

@lru_cache(None)
def g(s1, s2, m):
    if s1 + s2 >= 171:
        return m % 2 == 0
    if m == 0:
        return False
    h = [g(s1 + 1, s2, m - 1), g(s1, s2 + 1, m - 1),
         g(s1 * 2, s2, m - 1), g(s1, s2 * 2, m - 1)]
    return any(h) if m % 2 else all(h)

for s2 in range(1, 146):
    if not g(25, s2, 2) and g(25, s2, 4):   # задание 21
        print('21, две кучи:', s2)
