"""№ 28. План электрификации."""
from measure import run


def solve(stream):
    first = stream.readline().split()
    n, k = int(first[0]), int(first[1])
    stations = stream.readline().split()
    cost = [[int(x) for x in stream.readline().split()] for _ in range(n)]
    used = [False] * n
    near = [100001] * n
    # Станции можно подключить бесплатно к условному общему источнику.
    for i in range(k):
        near[int(stations[i]) - 1] = 0

    total = 0
    for _ in range(n):
        v = -1
        for i in range(n):
            if not used[i] and (v < 0 or near[i] < near[v]):
                v = i
        used[v] = True
        total += near[v]
        # Сравниваем цены отдельных линий, не длины путей.
        for u in range(n):
            if not used[u] and cost[v][u] < near[u]:
                near[u] = cost[v][u]
    return total


if __name__ == "__main__":
    run(solve)
