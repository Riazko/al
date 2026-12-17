"""№ 6. Индикатор."""
from measure import run

# Количество горящих полосок для цифр 0, 1, ..., 9.
COST = [6, 2, 5, 5, 4, 5, 6, 3, 7, 6]


def build(n, k, descending):
    result = [""] * n
    digits = range(9, -1, -1) if descending else range(10)
    for i in range(n):
        rest = n - i - 1
        for d in digits:
            if i == 0 and n > 1 and d == 0:
                continue
            left = k - COST[d]
            # Оставшиеся разряды должны потратить ровно left полосок.
            if 2 * rest <= left <= 7 * rest:
                result[i] = str(d)
                k = left
                break
    return "".join(result)


def solve(stream):
    data = stream.readline().split()
    n, k = int(data[0]), int(data[1])
    if k < 2 * n or k > 7 * n:
        return "NO SOLUTION"
    return build(n, k, False) + "\n" + build(n, k, True)


if __name__ == "__main__":
    run(solve)
