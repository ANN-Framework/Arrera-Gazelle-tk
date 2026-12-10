from tkinter import messagebox
from arrera_tk import aButton, aOptionMenu
from .base_modern_section import BaseModernSection


class SearchModernSection(BaseModernSection):
    """Search engine settings page."""

    def __init__(self, parent, windows, gest_user, list_search_engines: list[str]):
        super().__init__(parent, windows, gest_user)
        self.__list_search_engines = list_search_engines
        self._build_ui()

    def _build_ui(self):
        self._add_page_header("Moteur de recherche", "Moteur utilisé pour les recherches web de l'assistant")

        body = self._create_card("Moteur par défaut")
        self.__menu_search = aOptionMenu(body, value=self.__list_search_engines)
        self.__menu_search.pack(fill="x", pady=(2, 10))
        aButton(body, text="Enregistrer", height=34, command=self.__save_search).pack(anchor="e")

    def _refresh(self):
        current = self._gestUser.getMoteurRecherche()
        if current and current in self.__list_search_engines:
            self.__menu_search.set(current)

    def __save_search(self):
        if self._gestUser.setMoteurRecherche(self.__menu_search.getValue()):
            messagebox.showinfo("Paramètres", "Le moteur de recherche a bien été enregistré")
