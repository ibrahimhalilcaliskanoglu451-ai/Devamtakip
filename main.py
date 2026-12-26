"""DevamTakip: devamsızlık takip ve risk analizi.

Pencereli arayüz: python main.py   |   Konsol menüsü: python main.py konsol
"""

import sys

from src import arayuz, gui

if __name__ == "__main__":
    if "konsol" in sys.argv:
        arayuz.calistir()
    else:
        gui.calistir()
