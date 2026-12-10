from tkinter import END, messagebox
from arrera_tk import aButton
from .base_modern_section import BaseModernSection


class GPSModernSection(BaseModernSection):
    """Home and work structured addresses page."""

    def __init__(self, parent, windows, gest_user):
        super().__init__(parent, windows, gest_user)
        self._build_ui()

    def _build_ui(self):
        self._add_page_header("Vos adresses", "Adresses utilisées pour la mobilité et la météo")

        dom_body = self._create_card("Adresse du domicile")
        self.__dom_rue = self._create_field(dom_body, "Adresse")
        self.__dom_cp = self._create_field(dom_body, "Code postal")
        self.__dom_ville = self._create_field(dom_body, "Ville")
        aButton(dom_body, text="Enregistrer le domicile", height=34, command=self.__save_domicile).pack(
            anchor="e", pady=(4, 0)
        )

        trav_body = self._create_card("Adresse du travail")
        self.__trav_rue = self._create_field(trav_body, "Adresse")
        self.__trav_cp = self._create_field(trav_body, "Code postal")
        self.__trav_ville = self._create_field(trav_body, "Ville")
        aButton(trav_body, text="Enregistrer le travail", height=34, command=self.__save_travail).pack(
            anchor="e", pady=(4, 0)
        )

    @staticmethod
    def __fill_fields(entries, town: str, cp: str, addr: str):
        for e in entries:
            e.delete(0, END)
        street = addr.removesuffix(town).strip() if town else addr
        if street and street != "Non renseignée":
            entries[0].insert(0, street)
        if cp and cp != "00000":
            entries[1].insert(0, cp)
        if town:
            entries[2].insert(0, town)

    def _refresh(self):
        self.__fill_fields(
            (self.__dom_rue, self.__dom_cp, self.__dom_ville),
            self._gestUser.get_town_home(),
            self._gestUser.get_postal_home(),
            self._gestUser.get_adresse_home(),
        )
        self.__fill_fields(
            (self.__trav_rue, self.__trav_cp, self.__trav_ville),
            self._gestUser.get_town_work(),
            self._gestUser.get_postal_work(),
            self._gestUser.get_adresse_work(),
        )

    def __save_address(self, entries, setter, label: str):
        rue = entries[0].get().strip()
        cp = entries[1].get().strip()
        ville = entries[2].get().strip()
        if not rue or not cp or not ville:
            messagebox.showerror(
                "Paramètres", "Tous les champs (adresse, code postal, ville) doivent être remplis"
            )
            return
        if setter(rue, cp, ville):
            messagebox.showinfo("Paramètres", f"L'adresse de {label} a bien été enregistrée")
        else:
            messagebox.showerror("Paramètres", f"Erreur lors de l'enregistrement de l'adresse de {label}")

    def __save_domicile(self):
        self.__save_address(
            (self.__dom_rue, self.__dom_cp, self.__dom_ville),
            self._gestUser.set_home_adresse,
            "domicile",
        )

    def __save_travail(self):
        self.__save_address(
            (self.__trav_rue, self.__trav_cp, self.__trav_ville),
            self._gestUser.set_work_adresse,
            "travail",
        )
