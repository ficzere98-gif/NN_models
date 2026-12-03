"""A négy surrogate (LSTM/PINN/PIRNN/UDE) tanítása B(t), T(t) profilokra, mentése és összevetése.

Kód: modulok/surrogate_tanitas/Main.py
Eredmény: eredmenyek/surrogate/, modellek: modellek/surrogate_20260917/
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent / 'modulok' / 'kozos'))
from utvonalak import futtat

if __name__ == '__main__':
    futtat('surrogate_tanitas', 'Main.py', 'surrogate_mag')
