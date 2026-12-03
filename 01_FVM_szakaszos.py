"""FVM referenciamodell, szakaszos üzem (B=0). Ábrákat mutat, fájlba nem ment.

Kód: modulok/alapmodell/Main_batch.py
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent / 'modulok' / 'kozos'))
from utvonalak import futtat

if __name__ == '__main__':
    futtat('alapmodell', 'Main_batch.py')
