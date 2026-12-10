from tkinter import END, filedialog, messagebox
from arrera_tk import aButton, aEntryLengend, aFrame, aLabel, aOptionMenu, aText
from .base_section import BaseSection


class SoftwareSection(BaseSection):
    """External software management section."""

    def __init__(self, windows, gest_user, on_open_section, back_frame):
        super().__init__(windows, gest_user, on_open_section, back_frame)
        self._build_ui()

    def _build_ui(self):
        self.__welcome_frame = aFrame(self._frame, width=500, height=330)
        self.__add_frame = aFrame(self._frame, width=500, height=330)
        self.__suppr_frame = aFrame(self._frame, width=500, height=330)
        self.__list_frame = aFrame(self._frame, width=500, height=330)

        titles = [
            aLabel(self.__welcome_frame, text="Gestion des logiciels", police_size=25),
            aLabel(self.__add_frame, text="Nom du logiciel à ajouter", police_size=25),
            aLabel(self.__suppr_frame, text="Suppression d'un logiciel", police_size=25),
            aLabel(self.__list_frame, text="Liste des logiciels enregistrés", police_size=25),
        ]

        self.__list_software = aText(
            self.__list_frame, width=450, height=250, wrap="word", state="normal"
        )

        btn_add = aButton(
            self.__welcome_frame, text="Ajout\nd'un\nlogiciel", command=self.__view_add, size=15
        )
        btn_suppr = aButton(
            self.__welcome_frame, text="Suppression\nd'un\nlogiciel", command=self.__view_suppr, size=15
        )
        btn_list = aButton(
            self.__welcome_frame, text="Logiciels\nSauvegardés", command=self.__view_list, size=15
        )

        btn_valider_add = aButton(self.__add_frame, text="Valider", command=self.__add_soft)
        btn_valider_suppr = aButton(self.__suppr_frame, text="Valider", command=self.__suppr_soft)

        btn_back = [
            aButton(self.__suppr_frame, text="Retour", command=self.show),
            aButton(self.__list_frame, text="Retour", command=self.show),
            aButton(self.__add_frame, text="Retour", command=self.show),
        ]

        self.__entry_add = aEntryLengend(self.__add_frame, text="Nom du logiciel", width=200)
        self.__menu_suppr = aOptionMenu(self.__suppr_frame, value=["", ""])

        for t in titles:
            t.placeTopCenter()
        for b in btn_back:
            b.placeBottomLeft()

        btn_add.placeLeftCenter()
        btn_suppr.placeRightCenter()
        btn_list.placeCenter()

        self.__entry_add.placeCenter()
        btn_valider_add.placeBottomRight()
        btn_valider_suppr.placeBottomRight()
        self.__list_software.placeCenter()

    def show(self):
        self._begin_show()
        self.__welcome_frame.pack()
        self.__add_frame.pack_forget()
        self.__suppr_frame.pack_forget()
        self.__list_frame.pack_forget()
        self._windows.update()

    def __view_add(self):
        self.__welcome_frame.pack_forget()
        self.__suppr_frame.pack_forget()
        self.__add_frame.pack()
        self.__entry_add.getEntry().delete(0, END)
        self._windows.update()

    def __view_suppr(self):
        list_soft = list(self._gestUser.getSoft().keys())
        if len(list_soft) == 0:
            messagebox.showerror("Erreur", "Aucun logiciel n'a été enregistré")
            return
        self.__welcome_frame.pack_forget()
        self.__add_frame.pack_forget()
        self.__suppr_frame.pack()
        del self.__menu_suppr
        self.__menu_suppr = aOptionMenu(self.__suppr_frame, value=list_soft)
        self.__menu_suppr.placeCenter()

    def __view_list(self):
        self.__list_software.configure(state="normal")
        self.__list_software.delete(1.0, END)
        list_soft = list(self._gestUser.getSoft().keys())
        if len(list_soft) == 0:
            messagebox.showerror("Erreur", "Aucun logiciel n'a été enregistré")
            return
        for soft in list_soft:
            self.__list_software.insert(END, soft + "\n")
        self.__list_software.configure(state="disabled")
        self.__welcome_frame.pack_forget()
        self.__suppr_frame.pack_forget()
        self.__add_frame.pack_forget()
        self.__list_frame.pack()
        self._windows.update()

    def __add_soft(self):
        soft = self.__entry_add.getEntry().get()
        if soft == "":
            messagebox.showerror("Erreur", "Le nom du logiciel ne peut pas être vide")
            return
        path = filedialog.askopenfilename(
            title=f"Sélectionner le programme pour {soft}",
            filetypes=[("Exécutables / Applications", "*.*")],
        )
        if path and self._gestUser.setSoft(soft, path):
            messagebox.showinfo("Paramètres", "Le logiciel a bien été ajouté")
        self.__entry_add.getEntry().delete(0, END)
        self.show()

    def __suppr_soft(self):
        soft = self.__menu_suppr.getValue()
        if not self._gestUser.removeSoft(soft):
            messagebox.showinfo("Paramètres", "Le logiciel n'a pas pu être supprimé.")
        else:
            messagebox.showinfo("Paramètres", "Le logiciel a bien été supprimé")
        self.show()
