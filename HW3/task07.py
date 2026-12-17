"""№ 7. Коррозия металла."""
from measure import run


def arrange(a, b, n):
    # Сортировка вставками по убыванию a[i] / b[i].
    order = [0] * n
    for i in range(n):
        j = i
        while j > 0:
            prev = order[j - 1]
            if a[prev] * b[i] >= a[i] * b[prev]:
                break
            order[j] = prev
            j -= 1
        order[j] = i
    return order


def solve(stream):
    n = int(stream.readline())
    a, b = [0.0] * n, [0.0] * n
    budget = 0.0
    for i in range(n):
        row = stream.readline().split()
        a[i], b[i] = float(row[0]), float(row[1])
        budget += b[i]

    order = arrange(a, b, n)
    elapsed = 0.0
    for i in order:
        weight = a[i] + b[i]
        if budget <= weight:
            # В этом листе жидкости встретятся. Доля A равна budget/weight.
            elapsed += a[i] * (budget / weight)
            break
        budget -= weight
        elapsed += a[i]

    numbers = [str(i + 1) for i in order]
    return f"{elapsed:.6f}\n" + " ".join(numbers)


if __name__ == "__main__":
    run(solve)
