"""FVM referenciamodell, folyamatos üzem. Ábrákat mutat, fájlba nem ment.

Kód: modulok/alapmodell/Main_folyamatos.py
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent / 'modulok' / 'kozos'))
from utvonalak import futtat

if __name__ == '__main__':
    futtat('alapmodell', 'Main_folyamatos.py')
