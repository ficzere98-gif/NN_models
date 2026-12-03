"""Surrogate-modellek tanítása tiszta FVM-adatokon (preset: full/pilot/smoke).

Kód: modulok/extrapolacio/01_TANITAS.py
Eredmény: modellek/extrapolacio/<preset>/
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent / 'modulok' / 'kozos'))
from utvonalak import futtat

if __name__ == '__main__':
    futtat('extrapolacio', '01_TANITAS.py')
