from tkinter import messagebox
from arrera_tk import aButton, aLabel, aOptionMenu
from .base_section import BaseSection


class SearchSection(BaseSection):
    """Search engine selection section."""

    def __init__(
        self,
        windows,
        gest_user,
        list_search_engines: list[str],
        on_open_section,
        back_frame,
        on_back_home,
    ):
        super().__init__(windows, gest_user, on_open_section, back_frame)
        self.__list_search_engines = list_search_engines
        self.__on_back_home = on_back_home
        self._build_ui()

    def _build_ui(self):
        title = aLabel(self._frame, text="Gestion du moteur de recherche", police_size=25)
        btn_valider = aButton(self._frame, text="Valider", command=self.__save_search)
        self.__mSearch = aOptionMenu(self._frame, value=self.__list_search_engines)

        title.placeTopCenter()
        self.__mSearch.placeCenter()
        btn_valider.placeBottomCenter()

    def show(self):
        self._begin_show()

    def __save_search(self):
        if self._gestUser.setMoteurRecherche(self.__mSearch.getValue()):
            messagebox.showinfo("Paramètres", "Le moteur de recherche a bien été enregistré")
        self.__on_back_home()
