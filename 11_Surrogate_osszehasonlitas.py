"""A mentett surrogate-modellek összehasonlítása (ID/OOD), újratanítás nélkül.

Kód: modulok/surrogate_tanitas/Compare_models.py
Eredmény: eredmenyek/surrogate/Compare_models/
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent / 'modulok' / 'kozos'))
from utvonalak import futtat

if __name__ == '__main__':
    futtat('surrogate_tanitas', 'Compare_models.py', 'surrogate_mag')
