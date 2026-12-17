"""№ 9. Валютные махинации."""
from measure import run


def kopecks(token):
    # Точная цена валюты в целых копейках, включая записи 5 и 5.3.
    parts = token.split(b".")
    fraction = parts[1] if len(parts) == 2 else b""
    return int(parts[0] or b"0") * 100 + int((fraction + b"00")[:2])


def solve(stream):
    n = int(stream.readline())
    row = stream.readline().split()
    usd, eur = kopecks(row[0]), kopecks(row[1])
    # Лучший капитал в копейках есть дробь num / den.
    num, den = 10000, 1
    for day in range(1, n):
        row = stream.readline().split()
        new_usd, new_eur = kopecks(row[0]), kopecks(row[1])
        # Из трёх множителей выбираем больший без деления.
        top, bottom = 1, 1
        if new_usd > usd:
            top, bottom = new_usd, usd
        if new_eur * bottom > top * eur:
            top, bottom = new_eur, eur
        num *= top
        den *= bottom
        usd, eur = new_usd, new_eur

    # Округление до ближайшей копейки один раз в самом конце.
    cents = (2 * num + den) // (2 * den)
    return f"{cents // 100}.{cents % 100:02d}"


if __name__ == "__main__":
    run(solve)
