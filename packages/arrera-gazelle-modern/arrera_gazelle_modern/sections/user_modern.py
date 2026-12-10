from tkinter import END, messagebox
from arrera_tk import aButton, aOptionMenu
from .base_modern_section import BaseModernSection


class UserModernSection(BaseModernSection):
    """User profile settings page (name and gender)."""

    def __init__(self, parent, windows, gest_user, list_genre: list[str]):
        super().__init__(parent, windows, gest_user)
        self.__list_genre = list_genre
        self._build_ui()

    def _build_ui(self):
        self._add_page_header("Utilisateur", "Informations personnelles utilisées par l'assistant")

        # Identity card
        id_body = self._create_card("Identité")
        self.__entry_first = self._create_field(id_body, "Prénom")
        self.__entry_last = self._create_field(id_body, "Nom")
        btn_save_name = aButton(id_body, text="Enregistrer l'identité", height=34, command=self.__save_name)
        btn_save_name.pack(anchor="e", pady=(4, 0))

        # Gender card
        genre_body = self._create_card("Civilité / Genre")
        self.__menu_genre = aOptionMenu(genre_body, value=self.__list_genre)
        self.__menu_genre.pack(fill="x", pady=(2, 10))
        btn_save_genre = aButton(genre_body, text="Enregistrer la civilité", height=34, command=self.__save_genre)
        btn_save_genre.pack(anchor="e")

    def _refresh(self):
        self.__entry_first.delete(0, END)
        self.__entry_last.delete(0, END)
        first = self._gestUser.getFirstnameUser()
        last = self._gestUser.getLastnameUser()
        if first:
            self.__entry_first.insert(0, first)
        if last:
            self.__entry_last.insert(0, last)

        current_genre = self._gestUser.getGenre()
        if current_genre and current_genre in self.__list_genre:
            self.__menu_genre.set(current_genre)

    def __save_name(self):
        first = self.__entry_first.get().strip()
        last = self.__entry_last.get().strip()
        if not first:
            messagebox.showerror("Paramètres", "Le prénom de l'utilisateur ne peut pas être vide")
            return
        if not last:
            messagebox.showerror("Paramètres", "Le nom de l'utilisateur ne peut pas être vide")
            return

        ok_first = self._gestUser.setFirstnameUser(first)
        ok_last = self._gestUser.setLastnameUser(last)
        if ok_first and ok_last:
            messagebox.showinfo("Paramètres", "L'identité de l'utilisateur a bien été enregistrée")

    def __save_genre(self):
        genre = self.__menu_genre.getValue()
        if self._gestUser.setGenre(genre):
            messagebox.showinfo("Paramètres", "Le genre de l'utilisateur a bien été enregistré")
