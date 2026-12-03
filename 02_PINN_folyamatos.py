"""PINN tanítása és összevetése az FVM-mel, folyamatos üzem.

Kód: modulok/alapmodell/PINN_folymatos.py
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent / 'modulok' / 'kozos'))
from utvonalak import futtat

if __name__ == '__main__':
    futtat('alapmodell', 'PINN_folymatos.py')
