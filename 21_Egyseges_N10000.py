"""Egységes újramérés N=10000 cellás FVM-referenciával (alparancsok: adat, tanit, sor, refcheck, loss, hat, bt, ido).

Kód: modulok/egyseges_N10000/Main.py
Eredmény: eredmenyek/egyseges_N10000/, modellek/egyseges_N10000/
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent / 'modulok' / 'kozos'))
from utvonalak import futtat

if __name__ == '__main__':
    futtat('egyseges_N10000', 'Main.py', 'surrogate_mag')
