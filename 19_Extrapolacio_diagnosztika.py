"""Zajmentes határvizsgálat és opcionális FVM-finomítás, újratanítás nélkül.

Kód: modulok/extrapolacio/05_EXTRAPOLACIO_DIAGNOSZTIKA.py
Eredmény: eredmenyek/extrapolacio/abrak/
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent / 'modulok' / 'kozos'))
from utvonalak import futtat

if __name__ == '__main__':
    futtat('extrapolacio', '05_EXTRAPOLACIO_DIAGNOSZTIKA.py')
