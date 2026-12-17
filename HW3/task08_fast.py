"""Дополнительный запуск после сборки модуля build/fast08.py."""
from measure import run
from build.fast08 import solve

if __name__ == "__main__":
    run(solve)
