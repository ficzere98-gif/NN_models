"""LSTM tanítása és összevetése az FVM-mel, szakaszos üzem.

Kód: modulok/alapmodell/LSTM_batch.py
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent / 'modulok' / 'kozos'))
from utvonalak import futtat

if __name__ == '__main__':
    futtat('alapmodell', 'LSTM_batch.py')
