# cython: language_level=3, boundscheck=False, wraparound=False
"""Потоковый вариант для компиляции Cython. Вход соответствует условию."""
import cython


def solve(stream):
    block: bytes
    i: cython.Py_ssize_t
    size: cython.Py_ssize_t
    c: cython.int
    sign: cython.int = 1
    digits: cython.bint = False
    eof: cython.bint = False
    value: cython.longlong = 0
    left: cython.int = -1        # первым читаем N
    current: cython.longlong = 0
    best: cython.longlong = -2000000001

    # Незаконченные числа продолжаются в следующем блоке.
    while not eof:
        block = stream.read(4 * 1024 * 1024)
        if not block:
            block = b" "         # конец файла завершает число
            eof = True
        size = len(block)
        i = 0
        while i < size:
            c = block[i]
            i += 1
            if c >= 48:          # цифра в корректном входе
                value = value * 10 + c - 48
                digits = True
                continue
            if c == 45:          # знак минус
                sign = -1
                continue
            if not digits:       # пробелы или явный знак плюс
                continue
            if left < 0:
                if value:
                    left = value
            else:
                # Обновляем сумму только в конце числа.
                if current < 0:
                    current = 0
                current += sign * value
                if current > best:
                    best = current
                left -= 1
                if left == 0:
                    return best
            value = 0
            sign = 1
            digits = False
    raise ValueError("Недостаточно чисел во входном файле")
