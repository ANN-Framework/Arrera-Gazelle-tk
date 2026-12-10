from tkinter import END, messagebox
from arrera_tk import aButton, aEntryLengend, aFrame, aLabel, aOptionMenu, aText
from .base_section import BaseSection


class WebSection(BaseSection):
    """Web shortcuts management section."""

    def __init__(self, windows, gest_user, on_open_section, back_frame):
        super().__init__(windows, gest_user, on_open_section, back_frame)
        self._build_ui()

    def _build_ui(self):
        self.__welcome_frame = aFrame(self._frame, width=500, height=330)
        self.__add_frame = aFrame(self._frame, width=500, height=330)
        self.__del_frame = aFrame(self._frame, width=500, height=330)
        self.__list_frame = aFrame(self._frame, width=500, height=330)

        titles = [
            aLabel(self.__welcome_frame, text="Gestion des raccourcis\ninternet", police_size=25),
            aLabel(self.__add_frame, text="Ajouter un raccourci", police_size=25),
            aLabel(self.__del_frame, text="Supprimer un raccourci", police_size=25),
            aLabel(self.__list_frame, text="Liste des raccourcis enregistrés", police_size=25),
        ]

        btn_add = aButton(
            self.__welcome_frame, text="Ajouter\nun raccourci", command=self.__view_add, size=15
        )
        btn_del = aButton(
            self.__welcome_frame, text="Supprimer\nun raccourci", command=self.__view_del, size=15
        )
        btn_list = aButton(
            self.__welcome_frame, text="Raccourcis\nenregistrés", command=self.__view_list, size=15
        )

        btn_back = [
            aButton(self.__add_frame, text="Retour", command=self.show),
            aButton(self.__del_frame, text="Retour", command=self.show),
            aButton(self.__list_frame, text="Retour", command=self.show),
        ]

        btn_valider_add = aButton(self.__add_frame, text="Valider", command=self.__save_site)
        btn_valider_del = aButton(self.__del_frame, text="Valider", command=self.__suppr_site)

        self.__list_site = aText(self.__list_frame, width=450, height=250, wrap="word", state="normal")
        self.__entry_shortcut = [
            aEntryLengend(self.__add_frame, text="Nom", width=250),
            aEntryLengend(self.__add_frame, text="URL", width=250),
        ]
        self.__menu_site = aOptionMenu(self.__del_frame, value=["", ""])

        for t in titles:
            t.placeTopCenter()

        btn_add.placeLeftCenter()
        btn_del.placeRightCenter()
        btn_list.placeCenter()

        btn_valider_add.placeBottomRight()
        btn_valider_del.placeBottomRight()

        self.__entry_shortcut[0].placeCenterOnWidth(y=100)
        self.__entry_shortcut[1].placeCenterOnWidth(y=150)

        for b in btn_back:
            b.placeBottomLeft()

        self.__list_site.placeCenter()

    def show(self):
        self._begin_show()
        self.__add_frame.pack_forget()
        self.__del_frame.pack_forget()
        self.__list_frame.pack_forget()
        self.__welcome_frame.pack()
        self._windows.update()

    def __view_add(self):
        self.__entry_shortcut[0].getEntry().delete(0, END)
        self.__entry_shortcut[1].getEntry().delete(0, END)
        self.__add_frame.pack()
        self.__del_frame.pack_forget()
        self.__welcome_frame.pack_forget()
        self.__list_frame.pack_forget()
        self._windows.update()

    def __view_del(self):
        list_site = list(self._gestUser.getSite().keys())
        if len(list_site) == 0:
            messagebox.showerror("Erreur", "Aucun site web n'a été enregistré")
            return
        self.__add_frame.pack_forget()
        self.__del_frame.pack()
        self.__welcome_frame.pack_forget()
        del self.__menu_site
        self.__menu_site = aOptionMenu(self.__del_frame, value=list_site)
        self.__menu_site.placeCenter()

    def __view_list(self):
        list_site = list(self._gestUser.getSite().keys())
        if len(list_site) == 0:
            messagebox.showerror("Erreur", "Aucun site web n'a été enregistré")
            return
        self.__add_frame.pack_forget()
        self.__del_frame.pack_forget()
        self.__welcome_frame.pack_forget()
        self.__list_site.configure(state="normal")
        self.__list_site.delete(1.0, END)
        for site in list_site:
            self.__list_site.insert(END, site + "\n")
        self.__list_site.configure(state="disabled")
        self.__list_frame.pack()

    def __save_site(self):
        name = self.__entry_shortcut[0].getEntry().get()
        link = self.__entry_shortcut[1].getEntry().get()
        if name == "" or link == "":
            messagebox.showerror("Erreur", "Le nom ou le lien ne peut pas être vide")
            return
        if self._gestUser.setSite(name, link):
            messagebox.showinfo("Paramètres", "Le site web a bien été ajouté")
        self.__entry_shortcut[0].getEntry().delete(0, END)
        self.__entry_shortcut[1].getEntry().delete(0, END)
        self.show()

    def __suppr_site(self):
        site = self.__menu_site.getValue()
        if self._gestUser.removeSite(site):
            messagebox.showinfo("Paramètres", "Le site a bien été supprimé")
        self.show()
