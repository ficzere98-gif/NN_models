"""Fejlesztői regressziós ellenőrzések, rövid próbatanítással.

Kód: modulok/extrapolacio/04_ELLENORZES.py
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent / 'modulok' / 'kozos'))
from utvonalak import futtat

if __name__ == '__main__':
    futtat('extrapolacio', '04_ELLENORZES.py')
