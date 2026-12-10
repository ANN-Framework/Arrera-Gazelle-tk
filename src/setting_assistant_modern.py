import os
import sys

_pkg_modern_dir = os.path.abspath(
    os.path.join(os.path.dirname(__file__), "..", "packages", "arrera-gazelle-modern")
)
if _pkg_modern_dir not in sys.path:
    sys.path.insert(0, _pkg_modern_dir)

from arrera_tk import aTk
from arrera_gazelle_modern import arrera_gazelle_modern, confGazelle
from src.setting_assistant import create_conf


def launch_setting_modern():
    windows = aTk(theme="bleu-blanc")
    conf = confGazelle(iconSoft="asset/logo-six.png")
    gui = arrera_gazelle_modern(windows, create_conf(), conf)
    windows.geometry("550x700")
    windows.minsize(550, 700)
    gui.passFNCQuit(lambda: windows.destroy())
    gui.passFNCBTNIcon(lambda: print("Icon"))
    gui.active()
    windows.mainloop()
