from tkinter import END, filedialog, messagebox
from arrera_tk import aButton, aFrame, aLabel, aOptionMenu
from .base_modern_section import BaseModernSection


class SoftwareModernSection(BaseModernSection):
    """External software management page."""

    def __init__(self, parent, windows, gest_user):
        super().__init__(parent, windows, gest_user)
        self._build_ui()

    def _build_ui(self):
        self._add_page_header("Logiciels externes", "Applications lançables par l'assistant")

        add_body = self._create_card("Ajouter un logiciel")
        self.__entry_name = self._create_field(add_body, "Nom du logiciel")
        aButton(
            add_body,
            text="Choisir l'exécutable et ajouter",
            height=34,
            command=self.__add_soft,
        ).pack(anchor="e", pady=(4, 0))

        list_body = self._create_card("Logiciels enregistrés")
        self.__lbl_list = aLabel(list_body, text="", font=("Roboto", 12), justify="left")
        self.__lbl_list.pack(anchor="w", pady=(0, 8))

        del_row = aFrame(list_body, fg_color="transparent")
        del_row.pack(fill="x")
        self.__menu_suppr = aOptionMenu(del_row, value=[])
        self.__menu_suppr.pack(side="left", fill="x", expand=True, padx=(0, 8))
        self.__btn_suppr = aButton(del_row, text="Supprimer", height=34, command=self.__suppr_soft)
        self.__btn_suppr.pack(side="right")

    def _refresh(self):
        list_soft = list(self._gestUser.getSoft().keys())
        self.__menu_suppr.setValues(list_soft)
        if list_soft:
            self.__lbl_list.configure(text="\n".join(f"• {s}" for s in list_soft))
            self.__btn_suppr.configure(state="normal")
        else:
            self.__lbl_list.configure(text="Aucun logiciel enregistré")
            self.__btn_suppr.configure(state="disabled")

    def __add_soft(self):
        soft = self.__entry_name.get().strip()
        if not soft:
            messagebox.showerror("Erreur", "Le nom du logiciel ne peut pas être vide")
            return
        path = filedialog.askopenfilename(
            title=f"Sélectionner le programme pour {soft}",
            filetypes=[("Exécutables / Applications", "*.*")],
        )
        if path and self._gestUser.setSoft(soft, path):
            messagebox.showinfo("Paramètres", "Le logiciel a bien été ajouté")
            self.__entry_name.delete(0, END)
            self._refresh()

    def __suppr_soft(self):
        soft = self.__menu_suppr.getValue()
        if not soft:
            return
        if self._gestUser.removeSoft(soft):
            messagebox.showinfo("Paramètres", "Le logiciel a bien été supprimé")
        else:
            messagebox.showinfo("Paramètres", "Le logiciel n'a pas pu être supprimé.")
        self._refresh()
