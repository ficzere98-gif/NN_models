"""Zajmentes B–T extrapolációs teszt a mentett hálókkal. Nem tanít.

Kód: modulok/extrapolacio/02_TESZTELES.py
Eredmény: eredmenyek/extrapolacio/abrak/
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent / 'modulok' / 'kozos'))
from utvonalak import futtat

if __name__ == '__main__':
    futtat('extrapolacio', '02_TESZTELES.py')
