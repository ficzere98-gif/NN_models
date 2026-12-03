"""FVM + PINN + PIRNN + UDE + LSTM közös összehasonlítása, mindkét üzemben. TELJES TANÍTÁSOKAT INDÍT.

Kód: modulok/alapmodell/Osszehasonlitas.py
Eredmény: eredmenyek/alapmodell/
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent / 'modulok' / 'kozos'))
from utvonalak import futtat

if __name__ == '__main__':
    futtat('alapmodell', 'Osszehasonlitas.py')
