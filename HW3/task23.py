"""№ 23. Коврики."""
from measure import run

PLUS = 43  # код символа '+'


def solve(stream):
    row = stream.readline().split()
    n, m = int(row[0]), int(row[1])
    width = m + 2
    # Внешняя рамка из нулей исключает переход через край.
    grid = bytearray((n + 2) * width)
    for i in range(1, n + 1):
        start = i * width + 1
        grid[start:start + m] = stream.readline().strip()

    # Своя очередь на массиве. Координаты храним одним индексом.
    queue = [0] * (n * m)
    steps = [-1, 1, -width, width]
    count = 0
    for start in range(width, (n + 1) * width):
        if grid[start] != PLUS:
            continue
        count += 1
        head, tail = 0, 1
        queue[0] = start
        grid[start] = 0
        while head < tail:
            pos = queue[head]
            queue[head] = 0  # освобождаем уже обработанный индекс
            head += 1
            for step in steps:
                to = pos + step
                if grid[to] == PLUS:
                    # Метка при добавлении исключает повторы.
                    grid[to] = 0
                    queue[tail] = to
                    tail += 1
    return count


if __name__ == "__main__":
    run(solve)
