"""FVM cellaszám-függetlenségi vizsgálat. Gyors próba: --smoke

Kód: modulok/cellaszam/Main.py
Eredmény: eredmenyek/cellaszam/
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent / 'modulok' / 'kozos'))
from utvonalak import futtat

if __name__ == '__main__':
    futtat('cellaszam', 'Main.py')
