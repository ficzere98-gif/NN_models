"""Rövidített (pilot) tanítás, majd a pilot B–T teszt.

Kód: modulok/extrapolacio/03_PILOT.py
Eredmény: eredmenyek/extrapolacio/abrak/
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent / 'modulok' / 'kozos'))
from utvonalak import futtat

if __name__ == '__main__':
    futtat('extrapolacio', '03_PILOT.py')
