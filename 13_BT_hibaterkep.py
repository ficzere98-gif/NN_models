"""T–B hibatérképek a már betanított surrogate-modellekhez (beállítás: modulok/bt_hibaterkep/map_config.py).

Kód: modulok/bt_hibaterkep/Main.py
Eredmény: eredmenyek/bt_hibaterkep/
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent / 'modulok' / 'kozos'))
from utvonalak import futtat

if __name__ == '__main__':
    futtat('bt_hibaterkep', 'Main.py', 'surrogate_mag')
