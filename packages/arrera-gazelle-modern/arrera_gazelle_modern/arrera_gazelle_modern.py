from typing import Optional, Union
import customtkinter as ctk
from arrera_tk import aButton, aFrame, aImage, aOptionMenu, aTk, aTopLevel
from .conf_gazelle import confGazelle
from gestionnaire.gestion import gestionnaire
from librairy.travailJSON import jsonWork

from .sections import (
    GPSModernSection,
    GeneralModernSection,
    GithubModernSection,
    IAModernSection,
    MicroModernSection,
    SearchModernSection,
    SoftwareModernSection,
    UserModernSection,
    WebModernSection,
)


class arrera_gazelle_modern:
    """Responsive Gemini/Android-style settings interface for Arrera assistants."""

    COMPACT_BREAKPOINT = 680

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
        micro_enabled = cfg.micro_use
        resolved_icon = cfg.iconSoft
        genres = cfg.listGenre
        engines = cfg.listMoteurRecherche

        self.__root_frame = aFrame(self.__windows, corner_radius=0)
        self.__is_compact: Optional[bool] = None
        self.__current_key: str = "general"

        # Navigation bars
        sidebar_bg = ctk.ThemeManager.theme["CTkFrame"].get("top_fg_color", None)
        self.__sidebar = aFrame(self.__root_frame, width=195, corner_radius=0, fg_color=sidebar_bg)
        self.__sidebar.grid_propagate(False)
        self.__sidebar.columnconfigure(0, weight=1)

        self.__topbar = aFrame(self.__root_frame, height=54, corner_radius=0, fg_color=sidebar_bg)
        self.__topbar.columnconfigure(0, weight=1)
        self.__topbar.columnconfigure(1, weight=0)

        # Content area
        self.__content_area = aFrame(self.__root_frame, corner_radius=0, fg_color="transparent")

        # Assistant icon in sidebar (optional)
        self.__btn_icon: Optional[aButton] = None
        if resolved_icon:
            icon_assistant = aImage(path_light=resolved_icon, width=56, height=56)
            self.__btn_icon = aButton(
                self.__sidebar,
                image=icon_assistant,
                text="",
                corner_radius=12,
                width=72,
                height=72,
                fg_color="transparent",
            )
            self.__btn_icon.grid(row=0, column=0, padx=14, pady=(14, 10))

        # Sections registry
        self.__sections = {
            "general": ("Paramètres généraux", GeneralModernSection(self.__content_area, self.__windows, self.__gestUser)),
            "user": ("Utilisateur", UserModernSection(self.__content_area, self.__windows, self.__gestUser, genres)),
            "gps": ("Vos adresses", GPSModernSection(self.__content_area, self.__windows, self.__gestUser)),
            "ia": ("Intelligence IA", IAModernSection(self.__content_area, self.__windows, self.__gestUser)),
            "search": ("Recherche", SearchModernSection(self.__content_area, self.__windows, self.__gestUser, engines)),
            "software": ("Logiciels", SoftwareModernSection(self.__content_area, self.__windows, self.__gestUser)),
            "web": ("Raccourcis Web", WebModernSection(self.__content_area, self.__windows, self.__gestUser)),
        }

        if github_use:
            self.__sections["github"] = (
                "GitHub",
                GithubModernSection(self.__content_area, self.__windows, self.__gestUser),
            )

        if micro_enabled:
            self.__sections["micro"] = (
                "Micro & Voix",
                MicroModernSection(self.__content_area, self.__windows, self.__gestUser, self.__arrVoice),
            )

        self.__label_to_key = {label: key for key, (label, _) in self.__sections.items()}

        # Sidebar category buttons
        self.__default_btn_fg = ctk.ThemeManager.theme["CTkButton"].get("fg_color")
        self.__nav_buttons: dict[str, aButton] = {}
        row_idx = 1
        for key, (label, _) in self.__sections.items():
            btn = aButton(
                self.__sidebar,
                text=label,
                height=36,
                corner_radius=10,
                anchor="w",
                font=("Roboto", 13, "bold"),
                fg_color="transparent",
                command=lambda k=key: self.__select_section(k),
            )
            btn.grid(row=row_idx, column=0, sticky="ew", padx=10, pady=2)
            self.__nav_buttons[key] = btn
            row_idx += 1

        # Spacer in sidebar before Quit button
        self.__sidebar.rowconfigure(row_idx, weight=1)
        self.__btn_quit_sidebar = aButton(
            self.__sidebar, text="Retour", height=36, corner_radius=10
        )
        self.__btn_quit_sidebar.grid(row=row_idx + 1, column=0, sticky="ew", padx=12, pady=12)

        # Topbar controls (compact mode < 680 px)
        labels = [label for label, _ in self.__sections.values()]
        self.__topbar_menu = aOptionMenu(
            self.__topbar,
            value=labels,
            police_size=14,
            command=self.__on_topbar_select,
        )
        self.__topbar_menu.grid(row=0, column=0, sticky="ew", padx=(12, 8), pady=10)

        self.__btn_quit_topbar = aButton(
            self.__topbar, text="Retour", width=90, height=34, corner_radius=10
        )
        self.__btn_quit_topbar.grid(row=0, column=1, sticky="e", padx=(0, 12), pady=10)

        self.__windows.bind("<Configure>", self.__on_resize)

    def __on_resize(self, event):
        if event.widget is not self.__windows or event.width <= 1:
            return
        self.__apply_layout(event.width < self.COMPACT_BREAKPOINT)

    def __apply_layout(self, compact: bool):
        if compact == self.__is_compact:
            return
        self.__is_compact = compact

        if compact:
            self.__sidebar.grid_forget()
            self.__root_frame.columnconfigure(0, weight=1)
            self.__root_frame.columnconfigure(1, weight=0)
            self.__root_frame.rowconfigure(0, weight=0)
            self.__root_frame.rowconfigure(1, weight=1)
            self.__topbar.grid(row=0, column=0, sticky="ew")
            self.__content_area.grid(row=1, column=0, sticky="nsew")
        else:
            self.__topbar.grid_forget()
            self.__root_frame.columnconfigure(0, weight=0)
            self.__root_frame.columnconfigure(1, weight=1)
            self.__root_frame.rowconfigure(0, weight=1)
            self.__root_frame.rowconfigure(1, weight=0)
            self.__sidebar.grid(row=0, column=0, sticky="ns")
            self.__content_area.grid(row=0, column=1, sticky="nsew")

    def __on_topbar_select(self, selected_label: str):
        key = self.__label_to_key.get(selected_label)
        if key and key != self.__current_key:
            self.__select_section(key)

    def __select_section(self, key: str):
        for _, section in self.__sections.values():
            section.hide()

        self.__current_key = key
        label, section = self.__sections[key]
        section.show()

        for k, btn in self.__nav_buttons.items():
            btn.configure(fg_color=self.__default_btn_fg if k == key else "transparent")

        if self.__topbar_menu.getValue() != label:
            self.__topbar_menu.set(label)

    def active(self):
        self.__root_frame.pack(fill="both", expand=True)
        w = self.__windows.winfo_width()
        self.__apply_layout((w < self.COMPACT_BREAKPOINT) if w > 1 else True)
        self.__select_section(self.__current_key)

    def clearAllFrame(self):
        self.__root_frame.pack_forget()
        for _, section in self.__sections.values():
            section.hide()

    def passFNCQuit(self, fnc):
        self.__btn_quit_sidebar.configure(command=fnc)
        self.__btn_quit_topbar.configure(command=fnc)

    def passFNCBTNIcon(self, fnc):
        if self.__btn_icon is not None:
            self.__btn_icon.configure(command=fnc)

    def gettigerWordSet(self):
        if "micro" in self.__sections:
            return self.__sections["micro"][1].is_trigger_word_set()
        return len(self.__gestUser.getListWord()) != 0
