"""PINN–FVM pontossági térkép (101×101 B–T pont). Kapcsolók: --check, --smoke-test

Kód: modulok/bt_pontossag/Main.py
Eredmény: eredmenyek/bt_pontossag/
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent / 'modulok' / 'kozos'))
from utvonalak import futtat

if __name__ == '__main__':
    futtat('bt_pontossag', 'Main.py', 'surrogate_mag')
