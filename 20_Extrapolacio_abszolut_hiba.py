"""Abszolút és sima L2 hibatáblázatok, ID és OOD külön. Nem tanít.

Kód: modulok/extrapolacio/06_ABSZOLUT_HIBA.py
Eredmény: eredmenyek/extrapolacio/abszolut_hiba/
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent / 'modulok' / 'kozos'))
from utvonalak import futtat

if __name__ == '__main__':
    futtat('extrapolacio', '06_ABSZOLUT_HIBA.py')
