from tkinter import END, messagebox
from arrera_tk import aButton, aFrame, aLabel, aOptionMenu
from .base_modern_section import BaseModernSection


class WebModernSection(BaseModernSection):
    """Web shortcuts management page."""

    def __init__(self, parent, windows, gest_user):
        super().__init__(parent, windows, gest_user)
        self._build_ui()

    def _build_ui(self):
        self._add_page_header("Raccourcis Internet", "Sites web accessibles rapidement via l'assistant")

        add_body = self._create_card("Ajouter un raccourci")
        self.__entry_name = self._create_field(add_body, "Nom du raccourci")
        self.__entry_url = self._create_field(add_body, "URL")
        aButton(add_body, text="Ajouter", height=34, command=self.__save_site).pack(
            anchor="e", pady=(4, 0)
        )

        list_body = self._create_card("Raccourcis enregistrés")
        self.__lbl_list = aLabel(list_body, text="", font=("Roboto", 12), justify="left")
        self.__lbl_list.pack(anchor="w", pady=(0, 8))

        del_row = aFrame(list_body, fg_color="transparent")
        del_row.pack(fill="x")
        self.__menu_site = aOptionMenu(del_row, value=[])
        self.__menu_site.pack(side="left", fill="x", expand=True, padx=(0, 8))
        self.__btn_suppr = aButton(del_row, text="Supprimer", height=34, command=self.__suppr_site)
        self.__btn_suppr.pack(side="right")

    def _refresh(self):
        list_site = list(self._gestUser.getSite().keys())
        self.__menu_site.setValues(list_site)
        if list_site:
            self.__lbl_list.configure(text="\n".join(f"• {s}" for s in list_site))
            self.__btn_suppr.configure(state="normal")
        else:
            self.__lbl_list.configure(text="Aucun raccourci enregistré")
            self.__btn_suppr.configure(state="disabled")

    def __save_site(self):
        name = self.__entry_name.get().strip()
        link = self.__entry_url.get().strip()
        if not name or not link:
            messagebox.showerror("Erreur", "Le nom ou le lien ne peut pas être vide")
            return
        if self._gestUser.setSite(name, link):
            messagebox.showinfo("Paramètres", "Le site web a bien été ajouté")
        self.__entry_name.delete(0, END)
        self.__entry_url.delete(0, END)
        self._refresh()

    def __suppr_site(self):
        site = self.__menu_site.getValue()
        if not site:
            return
        if self._gestUser.removeSite(site):
            messagebox.showinfo("Paramètres", "Le site a bien été supprimé")
        self._refresh()
