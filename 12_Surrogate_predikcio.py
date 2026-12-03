"""Új vezérlési profil kiértékelése a mentett surrogate-modellel, tanítás nélkül.

Kód: modulok/surrogate_tanitas/Predict.py
Eredmény: eredmenyek/surrogate/prediction/
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent / 'modulok' / 'kozos'))
from utvonalak import futtat

if __name__ == '__main__':
    futtat('surrogate_tanitas', 'Predict.py', 'surrogate_mag')
