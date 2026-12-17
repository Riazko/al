"""Общий запуск. Ответ идёт в stdout или файл, измерения — в stderr."""
import sys
import time


def peak_mb():
    # Пиковый объём резидентной памяти всего процесса, включая Python.
    if sys.platform == "win32":
        import ctypes as c
        # Два поля DWORD, затем восемь полей SIZE_T.
        class Counters(c.Structure):
            _fields_ = [("size", c.c_uint32), ("faults", c.c_uint32),
                        ("peak", c.c_size_t), ("other", c.c_size_t * 7)]

        info = Counters()
        info.size = c.sizeof(info)
        query = c.windll.psapi.GetProcessMemoryInfo
        if not query(c.c_void_p(-1), c.byref(info), info.size):
            raise c.WinError()
        return info.peak / 1048576
    import resource
    rss = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    return rss / (1048576 if sys.platform == "darwin" else 1024)


def run(solve):
    # Без аргументов читаем из консоли. Можно передать путь к тесту.
    arg = sys.argv[1] if len(sys.argv) > 1 else ""
    files = arg == "--files"
    start = time.perf_counter_ns()
    if arg:
        with open("INPUT.TXT" if files else arg, "rb") as stream:
            answer = solve(stream)
    else:
        answer = solve(sys.stdin.buffer)
    if files:
        with open("OUTPUT.TXT", "w", encoding="ascii") as out:
            print(answer, file=out)
    else:
        print(answer, flush=True)
    elapsed = (time.perf_counter_ns() - start) / 1000000
    print(f"Время: {elapsed:.4f} мс", file=sys.stderr)
    print(f"Пик памяти: {peak_mb():.2f} МиБ", file=sys.stderr)
