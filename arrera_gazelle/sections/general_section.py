from tkinter import filedialog, messagebox
from arrera_tk import aButton, aFrame, aLabel, aSwicht
from .base_section import BaseSection


class GeneralSection(BaseSection):
    """General settings section (work folder, download folder, history)."""

    def __init__(self, windows, gest_user, on_open_section, back_frame):
        super().__init__(windows, gest_user, on_open_section, back_frame)
        self._build_ui()

    def _build_ui(self):
        self.__welcome_frame = aFrame(self._frame, width=500, height=330)
        self.__work_folder_frame = aFrame(self._frame, width=500, height=330)
        self.__download_folder_frame = aFrame(self._frame, width=500, height=330)

        titles = [
            aLabel(self.__welcome_frame, text="Paramètres généraux", police_size=25),
            aLabel(self.__work_folder_frame, text="Dossier de travail", police_size=25),
            aLabel(self.__download_folder_frame, text="Dossier de téléchargement", police_size=25),
        ]

        btn_folder_work = aButton(
            self.__welcome_frame,
            size=15,
            text="Gestion\ndu\ndossier de\ntravail\nArrera Work",
            command=self.__view_work_folder,
        )
        btn_folder_download = aButton(
            self.__welcome_frame,
            size=15,
            text="Gestion\ndu\ndossier\nde\ntéléchargement",
            command=self.__view_download_folder,
        )
        self.__btn_enable_hist = aSwicht(
            self.__welcome_frame,
            text="Activer l'historique",
            default_value=False,
            command=self.__set_hist_state,
        )

        self.__l_state_work_folder = aLabel(self.__work_folder_frame, police_size=15)
        self.__btn_work_folder = aButton(self.__work_folder_frame, size=15)

        self.__l_state_download_folder = aLabel(self.__download_folder_frame, police_size=15)
        self.__btn_download_folder = aButton(self.__download_folder_frame, size=15)

        btn_back = [
            aButton(self.__work_folder_frame, text="Retour", command=self.show),
            aButton(self.__download_folder_frame, text="Retour", command=self.show),
        ]

        for t in titles:
            t.placeTopCenter()
        for b in btn_back:
            b.placeBottomLeft()

        btn_folder_work.placeLeftCenter()
        btn_folder_download.placeRightCenter()
        self.__btn_enable_hist.placeBottomCenter()

        self.__l_state_work_folder.placeCenter()
        self.__btn_work_folder.placeBottomCenter()

        self.__l_state_download_folder.placeCenter()
        self.__btn_download_folder.placeBottomCenter()

        self.__init_hist_switch()

    def __init_hist_switch(self):
        if self._gestUser.getHist() == 1:
            self.__btn_enable_hist.setOn()
        else:
            self.__btn_enable_hist.setOff()

    def show(self):
        self._begin_show()
        self.__welcome_frame.pack()
        self.__work_folder_frame.pack_forget()
        self.__download_folder_frame.pack_forget()
        self._windows.update()

    def __view_work_folder(self):
        self.__welcome_frame.pack_forget()
        self.__work_folder_frame.pack()
        self.__download_folder_frame.pack_forget()

        folder = self._gestUser.getWorkFolder()
        if folder == "":
            self.__l_state_work_folder.configure(
                text="Dossier de travail\nnon configuré", justify="center"
            )
            self.__btn_work_folder.configure(
                text="Configurer le dossier\nde travail\nArrera Work",
                command=self.__add_work_folder,
            )
        else:
            self.__l_state_work_folder.configure(
                text=f"Emplacement du dossier de travail :\n{folder}", justify="center"
            )
            self.__btn_work_folder.configure(
                text="Supprimer le dossier\nde travail\nArrera Work",
                command=self.__del_work_folder,
            )
        self._windows.update()

    def __add_work_folder(self):
        folder = filedialog.askdirectory(title="Sélectionner le dossier de travail Arrera Work")
        if folder and self._gestUser.setWorkFolder(folder):
            messagebox.showinfo("Paramètres", "Le dossier de travail a bien été enregistré")
        self.show()

    def __del_work_folder(self):
        if self._gestUser.removeWorkFolder():
            messagebox.showinfo("Paramètres", "Le dossier de travail a bien été supprimé")
        self.show()

    def __view_download_folder(self):
        self.__welcome_frame.pack_forget()
        self.__work_folder_frame.pack_forget()
        self.__download_folder_frame.pack()

        folder = self._gestUser.getVideoDownloadFolder()
        if folder == "":
            self.__l_state_download_folder.configure(
                text="Dossier de téléchargement\nnon configuré", justify="center"
            )
            self.__btn_download_folder.configure(
                text="Configurer le dossier\nde téléchargement",
                command=self.__add_download_folder,
            )
        else:
            self.__l_state_download_folder.configure(
                text=f"Emplacement du dossier de téléchargement :\n{folder}", justify="center"
            )
            self.__btn_download_folder.configure(
                text="Supprimer le dossier\nde téléchargement",
                command=self.__del_download_folder,
            )
        self._windows.update()

    def __add_download_folder(self):
        folder = filedialog.askdirectory(title="Sélectionner le dossier de téléchargement")
        if folder and self._gestUser.setVideoDownloadFolder(folder):
            messagebox.showinfo("Paramètres", "Le dossier de téléchargement a bien été enregistré")
        self.show()

    def __del_download_folder(self):
        if self._gestUser.removeVideoDownloadFolder():
            messagebox.showinfo("Paramètres", "Le dossier de téléchargement a bien été supprimé")
        self.show()

    def __set_hist_state(self):
        enabled = bool(self.__btn_enable_hist.get())
        if self._gestUser.setHist(enabled):
            messagebox.showinfo("Paramètres", "L'état de l'historique a bien été enregistré")
        self.__init_hist_switch()
