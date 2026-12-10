from typing import Optional, Union
from arrera_tk import aButton, aFrame, aImage, aTk, aTopLevel
from gestionnaire.gestion import gestionnaire
from librairy.travailJSON import jsonWork

from .conf_gazelle import confGazelle
from .sections import (
    GPSSection,
    GeneralSection,
    GithubSection,
    IASection,
    MeteoSection,
    MicroSection,
    SearchSection,
    SoftwareSection,
    UserSection,
    WebSection,
)


class arrera_gazelle:
    """Main settings UI orchestrator for Arrera assistants."""

    def __init__(
        self,
        windows: Union[aTk, aTopLevel],
        gest: gestionnaire,
        conf: Optional[confGazelle] = None,
        file_setting: Optional[str] = None,
    ):
        self.__windows = windows
        self.__gestUser = gest.getUserConf()
        self.__arrVoice = gest.getArrVoice()

        if conf is not None:
            cfg = conf
        elif file_setting:
            json_setting = jsonWork(file_setting)
            cfg = confGazelle(
                iconSoft=json_setting.getContentJsonFlag("iconSoft"),
                github_integration=json_setting.getContentJsonFlag("github_integration") == "1",
                micro_use=json_setting.getContentJsonFlag("micro_use") == "1",
                listGenre=json_setting.getFlagListJson("listGenre") or confGazelle().listGenre,
                listMoteurRecherche=json_setting.getFlagListJson("listMoteurRecherche")
                or confGazelle().listMoteurRecherche,
            )
        else:
            cfg = confGazelle()

        github_use = cfg.github_integration
        micro_use = cfg.micro_use

        self.__main_frame = aFrame(self.__windows, width=500, height=400)
        self.__backFrame = aFrame(self.__windows, width=500, height=70)

        # Initialize sections
        self.__general_section = GeneralSection(
            self.__windows, self.__gestUser, self.__clearAll, self.__backFrame
        )
        self.__user_section = UserSection(
            self.__windows, self.__gestUser, cfg.listGenre, self.__clearAll, self.__backFrame
        )
        self.__meteo_section = MeteoSection(
            self.__windows, self.__gestUser, self.__clearAll, self.__backFrame
        )
        self.__ia_section = IASection(
            self.__windows, self.__gestUser, self.__clearAll, self.__backFrame
        )
        self.__gps_section = GPSSection(
            self.__windows, self.__gestUser, self.__clearAll, self.__backFrame
        )
        self.__search_section = SearchSection(
            self.__windows,
            self.__gestUser,
            cfg.listMoteurRecherche,
            self.__clearAll,
            self.__backFrame,
            self.__backAcceuil,
        )
        self.__web_section = WebSection(
            self.__windows, self.__gestUser, self.__clearAll, self.__backFrame
        )
        self.__software_section = SoftwareSection(
            self.__windows, self.__gestUser, self.__clearAll, self.__backFrame
        )
        self.__micro_section = MicroSection(
            self.__windows, self.__gestUser, self.__arrVoice, self.__clearAll, self.__backFrame
        )
        self.__github_section = GithubSection(
            self.__windows, self.__gestUser, self.__clearAll, self.__backFrame
        )

        self.__sections = [
            self.__general_section,
            self.__user_section,
            self.__meteo_section,
            self.__ia_section,
            self.__gps_section,
            self.__search_section,
            self.__web_section,
            self.__software_section,
            self.__micro_section,
            self.__github_section,
        ]

        # Main grid configuration
        for col in range(4):
            self.__main_frame.columnconfigure(col, weight=1)
        for row in range(4):
            self.__main_frame.rowconfigure(row, weight=1)

        icon_assistant = aImage(path_light=cfg.iconSoft, width=85, height=85) if cfg.iconSoft else None
        self.__btn_icon = aButton(
            self.__main_frame, image=icon_assistant, text="", corner_radius=8, width=125, height=125
        )

        btn_welcome = [
            aButton(self.__main_frame, text="Paramètres\ngénéraux", command=self.__general_section.show),
            aButton(self.__main_frame, text="Paramètres\nutilisateur", command=self.__user_section.show),
            aButton(self.__main_frame, text="Vos\nadresses", command=self.__gps_section.show),
            aButton(self.__main_frame, text="Intelligence\nartificielle", command=self.__ia_section.show),
            aButton(self.__main_frame, text="Paramètres\nde\nrecherche", command=self.__search_section.show),
            aButton(self.__main_frame, text="Logiciels\nexternes", command=self.__software_section.show),
            aButton(self.__main_frame, text="Raccourcis\nInternet", command=self.__web_section.show),
            aButton(self.__main_frame, text="Intégration\nGitHub", command=self.__github_section.show),
            aButton(self.__main_frame, text="Paramètres\ndu\nMicro", command=self.__micro_section.show),
        ]

        font_size = 11.4 if gest.getOSObjet().osMac() else 12.5
        for btn in btn_welcome:
            btn.configure(width=125, height=125, font=("Roboto", font_size, "bold"))

        self.__btn_back_assistant = aButton(self.__main_frame, text="Retour", width=125, height=125)
        self.__btn_back_assistant.configure(font=("Roboto", 12.5, "bold"))

        btn_back_welcome = aButton(
            self.__backFrame, text="Retour Accueil", command=self.__backAcceuil
        )
        btn_back_welcome.placeCenterRight()

        self.__main_frame.grid_propagate(False)

        index = 1
        for i in range(7):
            btn_welcome[i].grid(
                row=index // 4, column=index % 4, padx=10, pady=10, sticky="nsew"
            )
            index += 1

        if github_use:
            btn_welcome[7].grid(
                row=index // 4, column=index % 4, padx=10, pady=10, sticky="nsew"
            )
            index += 1

        if micro_use:
            btn_welcome[8].grid(
                row=index // 4, column=index % 4, padx=10, pady=10, sticky="nsew"
            )
            index += 1

        self.__coordinated_btn_back = [index // 4, index % 4]

    def active(self):
        self.__main_frame.pack()

    def __clearAll(self):
        self.__main_frame.pack_forget()
        self.__backFrame.pack_forget()
        for section in self.__sections:
            section.hide()

    def __backAcceuil(self):
        self.__clearAll()
        self.__main_frame.pack()

    def passFNCQuit(self, fnc):
        self.__btn_back_assistant.configure(command=fnc)
        self.__btn_back_assistant.grid(
            row=self.__coordinated_btn_back[0],
            column=self.__coordinated_btn_back[1],
            padx=10,
            pady=10,
            sticky="nsew",
        )

    def passFNCBTNIcon(self, fnc):
        self.__btn_icon.configure(command=fnc)
        self.__btn_icon.grid(row=0, column=0, padx=10, pady=10, sticky="nsew")

    def clearAllFrame(self):
        self.__clearAll()

    def gettigerWordSet(self):
        return self.__micro_section.is_trigger_word_set()
