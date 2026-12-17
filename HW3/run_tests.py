"""Проверка решений. С ключом --full добавляет два входа по 10^8 чисел."""
from pathlib import Path
import os
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parent
TESTS = ROOT / "tests"


def write_large(key, out):
    out.write(b"100000000\n")
    if key == "08_11":
        block = b"1 " * 100000
        for _ in range(1000):
            out.write(block)
    else:
        for start in range(1, 50000001, 50000):
            row = "".join(f"{i} -{i} " for i in range(start, start + 50000))
            out.write(row.encode("ascii"))
    out.flush()


def check_metal(data, answer, expected):
    lines = answer.splitlines()
    if len(lines) != 2:
        return False
    actual = float(lines[0])
    order = [int(x) - 1 for x in lines[1].split()]
    rows = data.read_text(encoding="ascii").splitlines()
    n = int(rows[0])
    if sorted(order) != list(range(n)):
        return False
    # Независимая проверка по временам подхода A и B к листу.
    sheets = [list(map(float, s.split())) for s in rows[1:]]
    left = 0.0
    right = sum(row[1] for row in sheets)
    for i in order:
        a, b = sheets[i]
        right -= b
        if left <= right + b + 1e-7 and right <= left + a + 1e-7:
            meet = (a*b + b*left + a*right) / (a + b)
            return abs(actual - meet) <= 0.001 and abs(actual - float(expected)) <= 0.001
        left += a
    return False


def execute(key, source, expected):
    task = key[:2]
    cmd = [sys.executable, "-B", str(ROOT / ("task" + task + ".py")), str(source)]
    env = os.environ.copy()
    env["PYTHONIOENCODING"] = "utf-8"
    done = subprocess.run(cmd, capture_output=True, encoding="utf-8", env=env)
    if done.returncode:
        raise RuntimeError(done.stderr)
    output = done.stdout.strip()
    lines = done.stderr.splitlines()
    ms = float(lines[-2].split()[-2])
    mb = float(lines[-1].split()[-2])
    if task == "07":
        correct = check_metal(source, output, expected)
    else:
        correct = output == expected.replace("|", "\n")
    time_limit = 2000 if task == "23" else 1000
    memory_limit = 16 if task in ("06", "07", "09") else (256 if task == "08" else 64)
    passed = correct and ms <= time_limit and mb <= memory_limit
    return [key, output, correct, ms, mb, passed]


def records(full=False):
    for line in (TESTS / "answers.txt").read_text(encoding="utf-8").splitlines():
        key, expected = line.split(" ", 1)
        if key in ("08_11", "08_12"):
            if not full:
                continue
            with tempfile.TemporaryDirectory() as folder:
                path = Path(folder) / "large.txt"
                with path.open("wb") as file:
                    write_large(key, file)
                yield execute(key, path, expected)
        else:
            yield execute(key, TESTS / (key + ".txt"), expected)


if __name__ == "__main__":
    total = ok = within = 0
    for key, result, correct, ms, mb, passed in records("--full" in sys.argv):
        total += 1
        ok += correct
        within += passed
        status = "OK" if passed else ("Превышен лимит" if correct else "Ошибка")
        print(f"{key:8} {ms:11.4f} мс  {mb:6.2f} МиБ  {status}", flush=True)
    print(f"Верные ответы: {ok}/{total}. В пределах лимитов: {within}/{total}.")
    if within < total:
        sys.exit(1)
