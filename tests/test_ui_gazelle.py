import os
import sys
import unittest

ROOT_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
CLASSIC_PKG_DIR = os.path.join(ROOT_DIR, "packages", "arrera-gazelle")
MODERN_PKG_DIR = os.path.join(ROOT_DIR, "packages", "arrera-gazelle-modern")

for p in (CLASSIC_PKG_DIR, MODERN_PKG_DIR):
    if p not in sys.path:
        sys.path.insert(0, p)

from arrera_tk import aTk
from arrera_gazelle import arrera_gazelle, confGazelle as ClassicConf
from arrera_gazelle_modern import arrera_gazelle_modern, confGazelle as ModernConf


class FakeOS:
    def osMac(self) -> bool:
        return sys.platform == "darwin"


class FakeArrVoice:
    def listen(self) -> int:
        return 0

    def getTextMicro(self) -> str:
        return "bonjour"


class FakeGestUser:
    def __init__(self):
        self.work_folder = ""
        self.download_folder = ""
        self.hist = 1
        self.first = "Jean"
        self.last = "Dupont"
        self.genre = "monsieur"
        self.home_addr = ("1 rue A", "75001", "Paris")
        self.work_addr = ("2 rue B", "69001", "Lyon")
        self.towns = ["Paris"]
        self.ia_model = ""
        self.downloaded_models = ["gemma-test"]
        self.search_engine = "google"
        self.softs = {"VSCode": "/usr/bin/code"}
        self.sites = {"Google": "https://google.com"}
        self.github_token = ""
        self.micro_sound = "1"
        self.voice = "fr_FR-siwis-medium"
        self.words = []

    def getWorkFolder(self): return self.work_folder
    def setWorkFolder(self, path): self.work_folder = path; return True
    def removeWorkFolder(self): self.work_folder = ""; return True

    def getVideoDownloadFolder(self): return self.download_folder
    def setVideoDownloadFolder(self, path): self.download_folder = path; return True
    def removeVideoDownloadFolder(self): self.download_folder = ""; return True

    def getHist(self): return self.hist
    def setHist(self, val): self.hist = 1 if val else 0; return True

    def getFirstnameUser(self): return self.first
    def setFirstnameUser(self, val): self.first = val; return True
    def getLastnameUser(self): return self.last
    def setLastnameUser(self, val): self.last = val; return True
    def getGenre(self): return self.genre
    def setGenre(self, val): self.genre = val; return True

    def get_town_home(self): return self.home_addr[2]
    def get_postal_home(self): return self.home_addr[1]
    def get_adresse_home(self): return f"{self.home_addr[0]} {self.home_addr[2]}"
    def set_home_adresse(self, rue, cp, ville): self.home_addr = (rue, cp, ville); return True

    def get_town_work(self): return self.work_addr[2]
    def get_postal_work(self): return self.work_addr[1]
    def get_adresse_work(self): return f"{self.work_addr[0]} {self.work_addr[2]}"
    def set_work_adresse(self, rue, cp, ville): self.work_addr = (rue, cp, ville); return True

    def getTowns(self): return list(self.towns)
    def addTown(self, t): self.towns.append(t); return True
    def removeTown(self, t): self.towns.remove(t); return True

    def get_ia_model(self): return self.ia_model
    def set_ia_model(self, model): self.ia_model = model; return True
    def get_model_downloaded(self): return list(self.downloaded_models)
    def get_recommended_ia_model(self): return "gemma-test"
    def get_list_model_ia_available(self): return ["gemma-test", "mistral-test"]
    def get_data_model_ia_available(self, model): return [model, "4B", "Modèle de test"]
    def download_ia_model(self, model): self.downloaded_models.append(model); return True
    def del_ia_model(self, model): self.downloaded_models.remove(model); return True
    def download_custom_ia_model(self, name, url, desc=""): return True

    def getMoteurRecherche(self): return self.search_engine
    def setMoteurRecherche(self, engine): self.search_engine = engine; return True

    def getSoft(self): return dict(self.softs)
    def setSoft(self, name, path): self.softs[name] = path; return True
    def removeSoft(self, name): self.softs.pop(name, None); return True

    def getSite(self): return dict(self.sites)
    def setSite(self, name, url): self.sites[name] = url; return True
    def removeSite(self, name): self.sites.pop(name, None); return True

    def getTokenGithub(self): return self.github_token
    def setTokenGithub(self, token): self.github_token = token; return True
    def delTokenGithub(self): self.github_token = ""; return True

    def getSoundMicro(self): return self.micro_sound
    def setSoundMicro(self, val): self.micro_sound = "1" if val else "0"; return True
    def get_list_voice_available(self): return ["fr_FR-siwis-medium", "fr_FR-upmc-medium"]
    def get_voice_selected(self): return self.voice
    def set_voice(self, v): self.voice = v; return True

    def getListWord(self): return list(self.words)
    def addWord(self, w): self.words.append(w); return True
    def removeWord(self, w): self.words.remove(w); return True


class FakeGestionnaire:
    def __init__(self):
        self.user_conf = FakeGestUser()
        self.voice = FakeArrVoice()
        self.os_obj = FakeOS()

    def getUserConf(self): return self.user_conf
    def getArrVoice(self): return self.voice
    def getOSObjet(self): return self.os_obj


class TestGazelleClassicUI(unittest.TestCase):
    def setUp(self):
        self.win = aTk(theme="bleu-blanc")
        self.win.withdraw()
        self.gest = FakeGestionnaire()
        self.gui = arrera_gazelle(self.win, self.gest, ClassicConf(iconSoft=""))

    def tearDown(self):
        self.win.destroy()

    def test_lifecycle_and_callbacks(self):
        called = {"quit": False, "icon": False}
        self.gui.passFNCQuit(lambda: called.__setitem__("quit", True))
        self.gui.passFNCBTNIcon(lambda: called.__setitem__("icon", True))
        self.gui.active()
        self.gui.clearAllFrame()
        self.assertFalse(self.gui.gettigerWordSet())
        self.gest.getUserConf().addWord("ok arrera")
        self.assertTrue(self.gui.gettigerWordSet())


class TestGazelleModernUI(unittest.TestCase):
    def setUp(self):
        self.win = aTk(theme="bleu-blanc")
        self.win.withdraw()
        self.gest = FakeGestionnaire()
        self.gui = arrera_gazelle_modern(self.win, self.gest, ModernConf(iconSoft=""))

    def tearDown(self):
        self.win.destroy()

    def test_lifecycle_navigation_and_responsive_breakpoint(self):
        self.gui.passFNCQuit(lambda: None)
        self.gui.passFNCBTNIcon(lambda: None)
        self.gui.active()

        # Test switching between all sections
        for key in ("general", "user", "gps", "ia", "search", "software", "web", "github", "micro"):
            self.gui._arrera_gazelle_modern__select_section(key)

        # Test responsive breakpoint (compact < 680 vs split-view >= 680)
        self.gui._arrera_gazelle_modern__apply_layout(True)
        self.assertTrue(self.gui._arrera_gazelle_modern__is_compact)
        self.gui._arrera_gazelle_modern__apply_layout(False)
        self.assertFalse(self.gui._arrera_gazelle_modern__is_compact)

        self.assertFalse(self.gui.gettigerWordSet())
        self.gest.getUserConf().addWord("ok arrera")
        self.assertTrue(self.gui.gettigerWordSet())

        self.gui.clearAllFrame()

    def test_optional_sections_disabled(self):
        gui = arrera_gazelle_modern(
            self.win,
            self.gest,
            ModernConf(iconSoft="", github_integration=False, micro_use=False),
        )
        sections = gui._arrera_gazelle_modern__sections
        self.assertNotIn("github", sections)
        self.assertNotIn("micro", sections)


if __name__ == "__main__":
    unittest.main()
