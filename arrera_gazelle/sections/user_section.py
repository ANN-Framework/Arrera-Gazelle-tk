from tkinter import END, messagebox
from arrera_tk import aButton, aEntry, aEntryLengend, aFrame, aLabel, aOptionMenu
from .base_section import BaseSection


class UserSection(BaseSection):
    """User settings section (first name, last name, gender)."""

    def __init__(self, windows, gest_user, json_setting, on_open_section, back_frame):
        super().__init__(windows, gest_user, on_open_section, back_frame)
        self.__jsonSetting = json_setting
        self._build_ui()

    def _build_ui(self):
        self.__welcome_frame = aFrame(self._frame, width=500, height=330)
        self.__name_frame = aFrame(self._frame, width=500, height=330)
        self.__genre_frame = aFrame(self._frame, width=500, height=330)

        titles = [
            aLabel(self.__welcome_frame, text="Gestion utilisateur", police_size=25),
            aLabel(self.__name_frame, text="Nom de l'utilisateur", police_size=25),
            aLabel(self.__genre_frame, text="Genre de l'utilisateur", police_size=25),
        ]

        entry_first = aEntryLengend(
            self.__name_frame, text="Prénom", bg=self.__name_frame.cget("fg_color")
        )
        entry_last = aEntryLengend(
            self.__name_frame, text="Nom", bg=self.__name_frame.cget("fg_color")
        )

        list_genre = self.__jsonSetting.getFlagListJson("listGenre")
        menu_genre = aOptionMenu(self.__genre_frame, value=list_genre)

        btn_name = aButton(
            self.__welcome_frame, text="Nom\nde\nl'utilisateur", command=self.__view_name
        )
        btn_genre = aButton(
            self.__welcome_frame, text="Genre\nde\nl'utilisateur", command=self.__view_genre
        )
        btn_valider_name = aButton(
            self.__name_frame,
            text="Valider",
            command=lambda: self.__save_name(entry_last.getEntry(), entry_first.getEntry()),
        )
        btn_valider_genre = aButton(
            self.__genre_frame,
            text="Valider",
            command=lambda: self.__save_genre(menu_genre),
        )
        btn_retour_name = aButton(self.__name_frame, text="Retour", command=self.show)
        btn_retour_genre = aButton(self.__genre_frame, text="Retour", command=self.show)

        for t in titles:
            t.placeTopCenter()

        btn_name.placeRightCenter()
        btn_genre.placeLeftCenter()

        btn_valider_name.placeBottomLeft()
        btn_valider_genre.placeBottomLeft()
        btn_retour_name.placeBottomRight()
        btn_retour_genre.placeBottomRight()

        entry_first.placeCenterOnWidth(60)
        entry_last.placeCenterOnWidth(140)
        menu_genre.placeCenter()

    def show(self):
        self._begin_show()
        self.__name_frame.pack_forget()
        self.__genre_frame.pack_forget()
        self.__welcome_frame.pack()
        self._windows.update()

    def __view_name(self):
        self.__name_frame.pack()
        self.__genre_frame.pack_forget()
        self.__welcome_frame.pack_forget()
        self._windows.update()

    def __view_genre(self):
        self.__name_frame.pack_forget()
        self.__genre_frame.pack()
        self.__welcome_frame.pack_forget()
        self._windows.update()

    def __save_name(self, e_last: aEntry, e_first: aEntry):
        first = str(e_first.get())
        last = str(e_last.get())
        if first == "":
            messagebox.showerror("Paramètres", "Le prénom de l'utilisateur ne peut pas être vide")
            return
        if self._gestUser.setFirstnameUser(first):
            messagebox.showinfo("Paramètres", "Le prénom de l'utilisateur a bien été enregistré")
        e_first.delete(0, END)

        if last == "":
            messagebox.showerror("Paramètres", "Le nom de l'utilisateur ne peut pas être vide")
            return
        if self._gestUser.setLastnameUser(last):
            messagebox.showinfo("Paramètres", "Le nom de l'utilisateur a bien été enregistré")
        e_last.delete(0, END)

        self.show()

    def __save_genre(self, menu: aOptionMenu):
        genre = menu.getValue()
        if self._gestUser.setGenre(genre):
            messagebox.showinfo("Paramètres", "Le genre de l'utilisateur a bien été enregistré")
        self.show()
