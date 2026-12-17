"""Запуск без распаковки архива. Пример: python HW3.zip 6 test.txt"""
import sys

if len(sys.argv) < 2:
    raise SystemExit("Укажите номер задачи: 6, 7, 8, 9, 23 или 28.")
task = sys.argv.pop(1)
if task in ("6", "06"):
    from task06 import solve
elif task in ("7", "07"):
    from task07 import solve
elif task in ("8", "08"):
    from task08 import solve
elif task in ("9", "09"):
    from task09 import solve
elif task == "23":
    from task23 import solve
elif task == "28":
    from task28 import solve
else:
    raise SystemExit("Нет такого номера задачи.")

from measure import run
run(solve)
