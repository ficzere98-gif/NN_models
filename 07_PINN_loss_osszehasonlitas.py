"""PINN loss-tagjainak összehasonlítása (hat változat külön tanítva).

Kód: modulok/pinn_loss/Main_osszehasonlitas.py
Eredmény: eredmenyek/pinn_loss/
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent / 'modulok' / 'kozos'))
from utvonalak import futtat

if __name__ == '__main__':
    futtat('pinn_loss', 'Main_osszehasonlitas.py')
