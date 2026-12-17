"""№ 8. Сумма элементов подмассива."""
from measure import run

BLOCK = 277200  # байт, не зависит от N
LOW = -2000000001  # меньше любого элемента


def describe(data):
    # Считаем сумму блока, его лучший префикс, суффикс и подмассив.
    words = data.split()
    total = ending = 0
    prefix = best = LOW
    for word in words:
        x = int(word)
        total += x
        if total > prefix:
            prefix = total
        # Переход Кадане для непустого подмассива.
        ending = x if ending < 0 else ending + x
        if ending > best:
            best = ending
    return [len(words), total, prefix, ending, best]


def solve(stream):
    # N может стоять в той же строке, что и все элементы.
    c = stream.read(1)
    while c and c.isspace():
        c = stream.read(1)
    header = b""
    while c and not c.isspace():
        header += c
        c = stream.read(1)
    left = int(header)
    ending = 0
    best = LOW
    previous = None
    tail = b""
    while left > 0:
        chunk = stream.readline() if stream.isatty() else stream.read(BLOCK)
        if not chunk and not tail:
            raise ValueError("Недостаточно чисел")
        data = tail + chunk
        # Не разрываем число при переходе через границу блока.
        cut = len(data)
        if chunk:
            while cut and data[cut - 1] > 32:
                cut -= 1
        tail = data[cut:]
        data = data[:cut]
        if data != previous:
            stats = describe(data)
            previous = data
        count, total, prefix, suffix, inside = stats
        if count == 0:
            continue
        left -= count
        # Лучший отрезок либо целиком слева/справа, либо пересекает стык.
        if inside > best:
            best = inside
        if ending + prefix > best:
            best = ending + prefix
        ending += total
        if suffix > ending:
            ending = suffix
    return best


if __name__ == "__main__":
    run(solve)
