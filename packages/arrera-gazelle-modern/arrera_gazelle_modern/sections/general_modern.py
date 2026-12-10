from tkinter import filedialog, messagebox
from arrera_tk import aButton, aFrame, aLabel, aSwicht
from .base_modern_section import BaseModernSection


class GeneralModernSection(BaseModernSection):
    """General settings page (work folder, download folder, history)."""

    def __init__(self, parent, windows, gest_user):
        super().__init__(parent, windows, gest_user)
        self._build_ui()

    def _build_ui(self):
        self._add_page_header("Paramètres généraux", "Dossiers système et historique des conversations")

        # Work folder card
        work_body = self._create_card("Dossier de travail Arrera Work")
        self.__lbl_work = aLabel(work_body, text="", font=("Roboto", 12), justify="left", wraplength=380)
        self.__lbl_work.pack(anchor="w", pady=(0, 8))

        work_btns = aFrame(work_body, fg_color="transparent")
        work_btns.pack(fill="x")
        self.__btn_work_set = aButton(work_btns, text="Configurer", height=34, command=self.__add_work_folder)
        self.__btn_work_set.pack(side="left", padx=(0, 8))
        self.__btn_work_del = aButton(work_btns, text="Supprimer", height=34, command=self.__del_work_folder)
        self.__btn_work_del.pack(side="left")

        # Download folder card
        dl_body = self._create_card("Dossier de téléchargement")
        self.__lbl_dl = aLabel(dl_body, text="", font=("Roboto", 12), justify="left", wraplength=380)
        self.__lbl_dl.pack(anchor="w", pady=(0, 8))

        dl_btns = aFrame(dl_body, fg_color="transparent")
        dl_btns.pack(fill="x")
        self.__btn_dl_set = aButton(dl_btns, text="Configurer", height=34, command=self.__add_download_folder)
        self.__btn_dl_set.pack(side="left", padx=(0, 8))
        self.__btn_dl_del = aButton(dl_btns, text="Supprimer", height=34, command=self.__del_download_folder)
        self.__btn_dl_del.pack(side="left")

        # History card
        hist_body = self._create_card("Historique", "Enregistrer l'historique des échanges avec l'assistant")
        self.__switch_hist = aSwicht(
            hist_body,
            text="Activer l'historique",
            default_value=False,
            command=self.__set_hist_state,
        )
        self.__switch_hist.pack(anchor="w")

    def _refresh(self):
        work_folder = self._gestUser.getWorkFolder()
        if work_folder:
            self.__lbl_work.configure(text=f"Dossier actuel : {work_folder}")
            self.__btn_work_del.configure(state="normal")
        else:
            self.__lbl_work.configure(text="Aucun dossier configuré")
            self.__btn_work_del.configure(state="disabled")

        dl_folder = self._gestUser.getVideoDownloadFolder()
        if dl_folder:
            self.__lbl_dl.configure(text=f"Dossier actuel : {dl_folder}")
            self.__btn_dl_del.configure(state="normal")
        else:
            self.__lbl_dl.configure(text="Aucun dossier configuré")
            self.__btn_dl_del.configure(state="disabled")

        if self._gestUser.getHist() == 1:
            self.__switch_hist.setOn()
        else:
            self.__switch_hist.setOff()

    def __add_work_folder(self):
        folder = filedialog.askdirectory(title="Sélectionner le dossier de travail Arrera Work")
        if folder and self._gestUser.setWorkFolder(folder):
            messagebox.showinfo("Paramètres", "Le dossier de travail a bien été enregistré")
            self._refresh()

    def __del_work_folder(self):
        if self._gestUser.removeWorkFolder():
            messagebox.showinfo("Paramètres", "Le dossier de travail a bien été supprimé")
            self._refresh()

    def __add_download_folder(self):
        folder = filedialog.askdirectory(title="Sélectionner le dossier de téléchargement")
        if folder and self._gestUser.setVideoDownloadFolder(folder):
            messagebox.showinfo("Paramètres", "Le dossier de téléchargement a bien été enregistré")
            self._refresh()

    def __del_download_folder(self):
        if self._gestUser.removeVideoDownloadFolder():
            messagebox.showinfo("Paramètres", "Le dossier de téléchargement a bien été supprimé")
            self._refresh()

    def __set_hist_state(self):
        enabled = bool(self.__switch_hist.getValue())
        if self._gestUser.setHist(enabled):
            messagebox.showinfo("Paramètres", "L'état de l'historique a bien été enregistré")
        self._refresh()
