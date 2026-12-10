from tkinter import END, messagebox
from arrera_tk import aButton, aEntryLengend, aFrame, aLabel
from .base_section import BaseSection


class GPSSection(BaseSection):
    """Home and work structured address management section."""

    def __init__(self, windows, gest_user, on_open_section, back_frame):
        super().__init__(windows, gest_user, on_open_section, back_frame)
        self._build_ui()

    def _build_ui(self):
        self.__welcome_frame = aFrame(self._frame, width=500, height=330)
        self.__domicile_frame = aFrame(self._frame, width=500, height=330)
        self.__travail_frame = aFrame(self._frame, width=500, height=330)

        titles = [
            aLabel(self.__welcome_frame, text="Gestion de vos adresses", police_size=25),
            aLabel(self.__domicile_frame, text="Adresse de votre Domicile", police_size=25),
            aLabel(self.__travail_frame, text="Adresse de votre Travail", police_size=25),
        ]

        btn_domicile = aButton(
            self.__welcome_frame, text="Adresse\nde\nDomicile", command=self.__view_domicile
        )
        btn_travail = aButton(
            self.__welcome_frame, text="Adresse\nde\nTravail", command=self.__view_travail
        )

        btn_valider = [
            aButton(self.__domicile_frame, text="Valider", command=self.__save_domicile),
            aButton(self.__travail_frame, text="Valider", command=self.__save_travail),
        ]
        btn_back = [
            aButton(self.__domicile_frame, text="Retour", command=self.show),
            aButton(self.__travail_frame, text="Retour", command=self.show),
        ]

        self.__dom_fields = self.__create_address_fields(self.__domicile_frame)
        self.__trav_fields = self.__create_address_fields(self.__travail_frame)

        for t in titles:
            t.placeTopCenter()

        btn_domicile.placeRightCenter()
        btn_travail.placeLeftCenter()

        for b in btn_valider:
            b.placeBottomLeft()
        for b in btn_back:
            b.placeBottomRight()

    @staticmethod
    def __create_address_fields(parent_frame: aFrame):
        bg = parent_frame.cget("fg_color")
        rue = aEntryLengend(parent_frame, text="Adresse", bg=bg, width=220)
        cp = aEntryLengend(parent_frame, text="Code Postal", bg=bg, width=220)
        ville = aEntryLengend(parent_frame, text="Ville", bg=bg, width=220)
        rue.placeCenterOnWidth(60)
        cp.placeCenterOnWidth(120)
        ville.placeCenterOnWidth(180)
        return rue, cp, ville

    @staticmethod
    def __populate_address_fields(fields, town: str, cp: str, addr: str):
        for f in fields:
            f.getEntry().delete(0, END)
        street = addr.removesuffix(town).strip() if town else addr
        if street and street != "Non renseignée":
            fields[0].getEntry().insert(0, street)
        if cp and cp != "00000":
            fields[1].getEntry().insert(0, cp)
        if town:
            fields[2].getEntry().insert(0, town)

    def show(self):
        self._begin_show()
        self.__domicile_frame.pack_forget()
        self.__travail_frame.pack_forget()
        self.__welcome_frame.pack()
        self._windows.update()

    def __view_domicile(self):
        self.__domicile_frame.pack()
        self.__travail_frame.pack_forget()
        self.__welcome_frame.pack_forget()
        self.__populate_address_fields(
            self.__dom_fields,
            self._gestUser.get_town_home(),
            self._gestUser.get_postal_home(),
            self._gestUser.get_adresse_home(),
        )
        self._windows.update()

    def __view_travail(self):
        self.__domicile_frame.pack_forget()
        self.__travail_frame.pack()
        self.__welcome_frame.pack_forget()
        self.__populate_address_fields(
            self.__trav_fields,
            self._gestUser.get_town_work(),
            self._gestUser.get_postal_work(),
            self._gestUser.get_adresse_work(),
        )
        self._windows.update()

    def __save_address(self, fields, setter, label: str):
        rue = fields[0].getEntry().get().strip()
        cp = fields[1].getEntry().get().strip()
        ville = fields[2].getEntry().get().strip()
        if not rue or not cp or not ville:
            messagebox.showerror(
                "Paramètres", "Tous les champs (adresse, code postal, ville) doivent être remplis"
            )
            return
        if setter(rue, cp, ville):
            messagebox.showinfo("Paramètres", f"L'adresse de {label} a bien été enregistrée")
            self.show()
        else:
            messagebox.showerror("Paramètres", f"Erreur lors de l'enregistrement de l'adresse de {label}")

    def __save_domicile(self):
        self.__save_address(self.__dom_fields, self._gestUser.set_home_adresse, "domicile")

    def __save_travail(self):
        self.__save_address(self.__trav_fields, self._gestUser.set_work_adresse, "travail")
