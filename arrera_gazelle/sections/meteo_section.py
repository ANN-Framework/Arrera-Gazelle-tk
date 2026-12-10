from tkinter import END, messagebox
from arrera_tk import aButton, aEntry, aFrame, aLabel, aOptionMenu
from .base_section import BaseSection


class MeteoSection(BaseSection):
    """Weather locations settings section."""

    def __init__(self, windows, gest_user, on_open_section, back_frame):
        super().__init__(windows, gest_user, on_open_section, back_frame)
        self._build_ui()

    def _build_ui(self):
        self.__welcome_frame = aFrame(self._frame, width=500, height=330)
        self.__domicile_frame = aFrame(self._frame, width=500, height=330)
        self.__travail_frame = aFrame(self._frame, width=500, height=330)
        self.__ville_frame = aFrame(self._frame, width=500, height=330)
        self.__suppr_frame = aFrame(self._frame, width=500, height=330)

        titles = [
            aLabel(self.__welcome_frame, text="Gestion de la météo", police_size=25),
            aLabel(self.__domicile_frame, text="Lieu Domicile", police_size=25),
            aLabel(self.__travail_frame, text="Lieu Travail", police_size=25),
            aLabel(self.__ville_frame, text="Autre Ville", police_size=25),
            aLabel(self.__suppr_frame, text="Supprimer un lieu", police_size=25),
        ]

        btn_domicile = aButton(
            self.__welcome_frame, text="Lieu\nDomicile", command=self.__view_domicile
        )
        btn_travail = aButton(
            self.__welcome_frame, text="Lieu\nTravail", command=self.__view_travail
        )
        btn_ville = aButton(
            self.__welcome_frame, text="Autre\nVille", command=self.__view_ville
        )
        btn_suppr = aButton(
            self.__welcome_frame, text="Supprimer un lieu", command=self.__view_suppr
        )

        btn_valider_dom = aButton(
            self.__domicile_frame, text="Valider", command=self.__save_domicile
        )
        btn_valider_trav = aButton(
            self.__travail_frame, text="Valider", command=self.__save_travail
        )
        btn_valider_ville = aButton(
            self.__ville_frame, text="Valider", command=self.__save_ville
        )
        btn_valider_suppr = aButton(
            self.__suppr_frame, text="Supprimer", command=self.__suppr_ville
        )

        btn_retour = [
            aButton(self.__domicile_frame, text="Retour", command=self.show),
            aButton(self.__travail_frame, text="Retour", command=self.show),
            aButton(self.__ville_frame, text="Retour", command=self.show),
            aButton(self.__suppr_frame, text="Retour", command=self.show),
        ]

        self.__entry_domicile = aEntry(self.__domicile_frame, width=300)
        self.__entry_travail = aEntry(self.__travail_frame, width=300)
        self.__entry_ville = aEntry(self.__ville_frame, width=300)
        self.__menu_suppr = aOptionMenu(self.__suppr_frame, value=["", ""])

        for t in titles:
            t.placeTopCenter()

        btn_domicile.placeRightCenter()
        btn_travail.placeLeftCenter()
        btn_ville.placeCenter()
        btn_suppr.placeBottomCenter()

        btn_valider_dom.placeBottomLeft()
        btn_valider_trav.placeBottomLeft()
        btn_valider_ville.placeBottomLeft()
        btn_valider_suppr.placeBottomLeft()
        for b in btn_retour:
            b.placeBottomRight()

        self.__entry_domicile.placeCenter()
        self.__entry_travail.placeCenter()
        self.__entry_ville.placeCenter()

    def __hide_subframes(self):
        self.__welcome_frame.pack_forget()
        self.__domicile_frame.pack_forget()
        self.__travail_frame.pack_forget()
        self.__ville_frame.pack_forget()
        self.__suppr_frame.pack_forget()

    def show(self):
        self._begin_show()
        self.__hide_subframes()
        self.__welcome_frame.pack()
        self._windows.update()

    def __view_domicile(self):
        self.__entry_domicile.delete(0, END)
        town = self._gestUser.get_town_home()
        if town:
            self.__entry_domicile.insert(0, town)
        self.__hide_subframes()
        self.__domicile_frame.pack()
        self._windows.update()

    def __view_travail(self):
        self.__entry_travail.delete(0, END)
        town = self._gestUser.get_town_work()
        if town:
            self.__entry_travail.insert(0, town)
        self.__hide_subframes()
        self.__travail_frame.pack()
        self._windows.update()

    def __view_ville(self):
        self.__entry_ville.delete(0, END)
        self.__hide_subframes()
        self.__ville_frame.pack()
        self._windows.update()

    def __view_suppr(self):
        list_ville = self._gestUser.getTowns()
        if not list_ville:
            messagebox.showerror("Erreur", "Aucune ville n'a été enregistrée")
            return
        self.__hide_subframes()
        self.__suppr_frame.pack()
        del self.__menu_suppr
        self.__menu_suppr = aOptionMenu(self.__suppr_frame, value=list_ville)
        self.__menu_suppr.placeCenter()

    def __save_domicile(self):
        domicile = self.__entry_domicile.get().strip()
        if domicile == "":
            messagebox.showerror("Paramètres", "Le lieu domicile ne peut pas être vide")
            return
        cp = self._gestUser.get_postal_home() or "00000"
        current_town = self._gestUser.get_town_home()
        rue = (
            self._gestUser.get_adresse_home().removesuffix(current_town).strip()
            if current_town
            else "Non renseignée"
        ) or "Non renseignée"
        if self._gestUser.set_home_adresse(rue, cp, domicile):
            messagebox.showinfo("Paramètres", "Le lieu domicile a bien été enregistré")
        self.__entry_domicile.delete(0, END)
        self.show()

    def __save_travail(self):
        travail = self.__entry_travail.get().strip()
        if travail == "":
            messagebox.showerror("Paramètres", "Le lieu travail ne peut pas être vide")
            return
        cp = self._gestUser.get_postal_work() or "00000"
        current_town = self._gestUser.get_town_work()
        rue = (
            self._gestUser.get_adresse_work().removesuffix(current_town).strip()
            if current_town
            else "Non renseignée"
        ) or "Non renseignée"
        if self._gestUser.set_work_adresse(rue, cp, travail):
            messagebox.showinfo("Paramètres", "Le lieu travail a bien été enregistré")
        self.__entry_travail.delete(0, END)
        self.show()

    def __save_ville(self):
        ville = self.__entry_ville.get()
        if ville == "":
            messagebox.showerror("Paramètres", "Le lieu ville ne peut pas être vide")
            return
        if self._gestUser.addTown(ville):
            messagebox.showinfo("Paramètres", "Le lieu ville a bien été enregistré")
        self.__entry_ville.delete(0, END)
        self.show()

    def __suppr_ville(self):
        ville = self.__menu_suppr.getValue()
        if ville == "":
            messagebox.showerror("Erreur", "Aucune ville n'a été sélectionnée")
            return
        if self._gestUser.removeTown(ville):
            messagebox.showinfo("Paramètres", "Le lieu a bien été supprimé")
        self.show()
